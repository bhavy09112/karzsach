"""AWS Lambda handler for POST /upload-url, POST /audit-screenshot, and Step Functions OCR stages."""

from __future__ import annotations

import json
import os
import re
import uuid
from typing import Any, Dict, List, Optional

from pydantic import ValidationError

from lambdas.audit_handler import build_anonymized_audit_record, persist_audit_dynamodb
from lambdas.common import (
    ApiDomainError,
    build_error_response,
    build_json_response,
    enforce_zero_pii,
    get_aws_client,
    get_http_method_and_path,
    logger,
    new_request_id,
    parse_json_body,
    sanitize_object_key,
)
from lambdas.forensics_adapter import parse_and_validate_ocr_text
from lambdas.schemas import (
    ScreenshotAuditRequest,
    UploadUrlRequest,
    format_pydantic_details,
    validate_upload_size,
)


def _extract_lines_from_rekognition(rek_response: Dict[str, Any]) -> str:
    detections = rek_response.get("TextDetections") or []
    lines = [
        str(det.get("DetectedText", "")).strip()
        for det in detections
        if det.get("Type") == "LINE" and det.get("DetectedText")
    ]
    return "\n".join(lines)


def _coerce_float(val: Any, *, strictly_positive: bool = False) -> Optional[float]:
    if isinstance(val, bool) or val is None:
        return None
    if isinstance(val, (int, float)):
        num = float(val)
    elif isinstance(val, str):
        cleaned = re.sub(r"(?:₹|rs\.?|inr|,|/-|\s)", "", val, flags=re.IGNORECASE)
        if not re.fullmatch(r"\d+(?:\.\d+)?", cleaned):
            return None
        num = float(cleaned)
    else:
        return None
    if num > 100_000_000:
        return None
    if strictly_positive and num <= 0.0:
        return None
    if num < 0.0:
        return None
    return num


def _sanitize_nova_overrides(raw_parsed: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize and bounds-check Bedrock Nova Lite output before merging with user overrides."""
    cleaned: Dict[str, Any] = {}
    for key, positive_only in (
        ("cash_price", True),
        ("emi_amount", True),
        ("instant_discount_lost", False),
        ("processing_fee", False),
    ):
        num = _coerce_float(raw_parsed.get(key), strictly_positive=positive_only)
        if num is not None:
            cleaned[key] = num

    raw_tenure = raw_parsed.get("tenure_months")
    if not isinstance(raw_tenure, bool) and raw_tenure is not None:
        if isinstance(raw_tenure, (int, float)):
            t_int = int(round(float(raw_tenure)))
        elif isinstance(raw_tenure, str):
            m = re.search(r"\d{1,3}", raw_tenure)
            t_int = int(m.group(0)) if m else 0
        else:
            t_int = 0
        if 1 <= t_int <= 600:
            cleaned["tenure_months"] = t_int

    raw_lender = raw_parsed.get("lender_name")
    if isinstance(raw_lender, str):
        lender = raw_lender.strip()[:120]
        if lender:
            try:
                enforce_zero_pii({"lender_name": lender})
                cleaned["lender_name"] = lender
            except ApiDomainError:
                pass
    return cleaned


def _invoke_nova_lite_fallback(raw_ocr_text: str) -> Optional[Dict[str, Any]]:
    """Invoke first-party Amazon Nova Lite via Bedrock Converse API ONLY when conservation gate fails."""
    if os.getenv("ENABLE_NOVA_FALLBACK", "true").lower() != "true":
        return None
    bedrock = get_aws_client("bedrock-runtime")
    if bedrock is None:
        return None

    model_id = os.getenv("NOVA_MODEL_ID", "amazon.nova-lite-v1:0")
    prompt = (
        "Extract ONLY numeric loan/EMI checkout offer values from the OCR lines below and return strict JSON "
        "with keys: cash_price (number|null), instant_discount_lost (number|null), emi_amount (number|null), "
        "tenure_months (int|null), processing_fee (number|null), lender_name (string|null). "
        "Return JSON only, no markdown.\n\nOCR:\n" + raw_ocr_text[:2500]
    )
    try:
        response = bedrock.converse(
            modelId=model_id,
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": 250, "temperature": 0.0},
        )
        blocks = response.get("output", {}).get("message", {}).get("content", [])
        text_out = "".join(b.get("text", "") for b in blocks if isinstance(b, dict)).strip()
        if not text_out:
            return None
        start = text_out.find("{")
        end = text_out.rfind("}")
        if start == -1 or end == -1:
            return None
        parsed = json.loads(text_out[start : end + 1])
        if not isinstance(parsed, dict):
            return None
        sanitized = _sanitize_nova_overrides(parsed)
        return sanitized or None
    except Exception as exc:  # pragma: no cover - AISPL / Bedrock fallback guard
        logger.warning("Bedrock Nova Lite fallback skipped (%s)", type(exc).__name__)
        return None


def _run_nova_override_merge(
    raw_text: str,
    user_overrides: Dict[str, Any],
    fallback_ocr: Optional[Dict[str, Any]] = None,
) -> tuple[Dict[str, Any], Dict[str, Any], str]:
    """Run Nova Lite extraction and merge with explicit user overrides safely."""
    nova_data = _invoke_nova_lite_fallback(raw_text)
    if not nova_data:
        ocr_res = fallback_ocr if fallback_ocr is not None else parse_and_validate_ocr_text(raw_text, overrides=user_overrides)
        return ocr_res, dict(user_overrides), "deterministic_ocr"

    merged: Dict[str, Any] = dict(nova_data)
    for k, v in user_overrides.items():
        if v is not None:
            merged[k] = v
    try:
        ocr_res = parse_and_validate_ocr_text(raw_text, overrides=merged)
        return ocr_res, merged, "bedrock_nova_lite_fallback"
    except ApiDomainError:
        ocr_res = fallback_ocr if fallback_ocr is not None else parse_and_validate_ocr_text(raw_text, overrides=user_overrides)
        return ocr_res, dict(user_overrides), "deterministic_ocr"


def _finalize_screenshot_audit(
    ocr_result: Dict[str, Any],
    overrides: Optional[Dict[str, Any]],
    store_anonymized: bool,
    demo_flag: bool,
    pipeline_source: str,
) -> Dict[str, Any]:
    extracted = ocr_result["extracted"]
    audit_payload: Optional[Dict[str, Any]] = ocr_result.get("audit")

    if audit_payload is not None and store_anonymized:
        category = (overrides or {}).get("category") or "ecommerce_nce"
        offer_stub = {
            "audit_mode": "no_cost_emi",
            "category": category,
            "lender_name": extracted.get("lender_name") or "Unknown Lender",
            "lender_tier": "unknown",
            "rate_type": "fixed",
            "demo_flag": demo_flag,
        }
        record = build_anonymized_audit_record(offer_stub, audit_payload)
        persist_audit_dynamodb(record)

    return {
        "ocr_status": ocr_result["ocr_status"],
        "confidence": float(ocr_result["confidence"]),
        "pipeline_source": pipeline_source,
        "extracted": extracted,
        "suspicious_fields": list(ocr_result.get("suspicious_fields", [])),
        "warnings": list(ocr_result.get("warnings", [])),
        "implied_apr_pct": ocr_result.get("implied_apr_pct"),
        "conservation_passed": bool(ocr_result.get("conservation_passed", False)),
        "audit": audit_payload,
    }


def handle_upload_url(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a 300s presigned S3 PUT URL for ephemeral 24h-TTL screenshot uploads."""
    enforce_zero_pii(payload)
    try:
        req = UploadUrlRequest(**payload)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Invalid upload-url request.",
            details=format_pydantic_details(exc),
        ) from exc

    validate_upload_size(req.content_length)

    ext = req.filename.rsplit(".", 1)[-1].lower()
    if ext == "jpeg":
        ext = "jpg"
    upload_id = str(uuid.uuid4())
    object_key = f"screenshots/{upload_id}.{ext}"

    bucket = os.getenv("SCREENSHOT_BUCKET", "").strip()
    s3 = get_aws_client("s3")
    if bucket and s3 is not None:
        upload_url = s3.generate_presigned_url(
            ClientMethod="put_object",
            Params={
                "Bucket": bucket,
                "Key": object_key,
                "ContentType": req.content_type,
            },
            ExpiresIn=300,
        )
    else:
        upload_url = f"http://localhost:8000/local-upload/{object_key}"

    return {
        "upload_id": upload_id,
        "upload_url": upload_url,
        "object_key": object_key,
        "expires_in_sec": 300,
    }


def _handle_step_function_task(event: Dict[str, Any]) -> Dict[str, Any]:
    """Handle internal Step Functions tasks (`conservation_check` and `nova_fallback`)."""
    action = event.get("step_action")
    if action == "conservation_check":
        step_input = event.get("input") or {}
        raw_text = step_input.get("raw_ocr_text") or ""
        if not raw_text and isinstance(step_input.get("rekognition_result"), dict):
            raw_text = _extract_lines_from_rekognition(step_input["rekognition_result"])

        enforce_zero_pii({"raw_ocr_text": raw_text, "overrides": step_input.get("overrides")})
        ocr_res = parse_and_validate_ocr_text(raw_text, overrides=step_input.get("overrides"))
        finalized = _finalize_screenshot_audit(
            ocr_res,
            overrides=step_input.get("overrides"),
            store_anonymized=bool(step_input.get("store_anonymized", False)),
            demo_flag=bool(step_input.get("demo_flag", False)),
            pipeline_source="step_functions_rekognition" if step_input.get("rekognition_result") else "deterministic_ocr",
        )
        finalized["raw_ocr_text"] = raw_text
        return finalized

    if action == "nova_fallback":
        raw_text = str(event.get("raw_ocr_text") or "")
        enforce_zero_pii({"raw_ocr_text": raw_text})
        user_overrides = event.get("overrides") or {}
        ocr_res, merged_overrides, source = _run_nova_override_merge(raw_text, user_overrides)
        if source != "bedrock_nova_lite_fallback":
            warnings: List[str] = list(ocr_res.get("warnings", []))
            warnings.append("Bedrock Nova Lite unavailable or skipped; please confirm numeric chips manually.")
            ocr_res["warnings"] = warnings
        return _finalize_screenshot_audit(
            ocr_res,
            overrides=merged_overrides,
            store_anonymized=bool(event.get("store_anonymized", False)),
            demo_flag=bool(event.get("demo_flag", False)),
            pipeline_source=source,
        )

    raise ApiDomainError(400, "BAD_REQUEST", "Unsupported Step Functions step_action.")


def handle_audit_screenshot(
    payload: Dict[str, Any],
    local_ocr_reader: Optional[Any] = None,
) -> Dict[str, Any]:
    """Validate screenshot audit request and execute OCR + numeric conservation pipeline."""
    enforce_zero_pii(payload)
    try:
        req = ScreenshotAuditRequest(**payload)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Invalid audit-screenshot request.",
            details=format_pydantic_details(exc),
        ) from exc

    safe_key: Optional[str] = sanitize_object_key(req.object_key) if req.object_key else None
    overrides = req.overrides.model_dump() if req.overrides else {}

    sfn_arn = os.getenv("STEP_FUNCTION_ARN", "").strip()
    bucket = os.getenv("SCREENSHOT_BUCKET", "").strip()
    if safe_key and not req.raw_ocr_text and sfn_arn and bucket:
        sfn = get_aws_client("stepfunctions")
        if sfn is not None:
            try:
                sfn_input = {
                    "object_key": safe_key,
                    "overrides": overrides,
                    "store_anonymized": req.store_anonymized,
                    "demo_flag": req.demo_flag,
                    "enable_nova_fallback": os.getenv("ENABLE_NOVA_FALLBACK", "true").lower() == "true",
                }
                exec_res = sfn.start_sync_execution(
                    stateMachineArn=sfn_arn,
                    input=json.dumps(sfn_input),
                )
                if exec_res.get("status") == "SUCCEEDED" and exec_res.get("output"):
                    out = json.loads(exec_res["output"])
                    enforce_zero_pii(out.get("extracted", {}))
                    return out
            except Exception as exc:  # pragma: no cover
                logger.warning("Step Functions execution fallback (%s)", type(exc).__name__)

    raw_text = req.raw_ocr_text or ""
    pipeline_source = "deterministic_ocr"

    if not raw_text and safe_key:
        if local_ocr_reader is not None:
            raw_text = local_ocr_reader(safe_key)
            pipeline_source = "local_uploaded_screenshot"
        else:
            rek = get_aws_client("rekognition")
            if rek is not None and bucket:
                try:
                    rek_res = rek.detect_text(Image={"S3Object": {"Bucket": bucket, "Name": safe_key}})
                    raw_text = _extract_lines_from_rekognition(rek_res)
                    pipeline_source = "rekognition_detect_text"
                except Exception as exc:  # pragma: no cover
                    logger.warning("Rekognition detect_text error (%s)", type(exc).__name__)

    enforce_zero_pii({"raw_ocr_text": raw_text})
    ocr_res = parse_and_validate_ocr_text(raw_text, overrides=overrides)
    if (
        ocr_res["ocr_status"] == "NEEDS_CONFIRM"
        and raw_text
        and os.getenv("ENABLE_NOVA_FALLBACK", "true").lower() == "true"
    ):
        ocr_res, overrides, fallback_source = _run_nova_override_merge(raw_text, overrides, fallback_ocr=ocr_res)
        if fallback_source == "bedrock_nova_lite_fallback":
            pipeline_source = fallback_source

    return _finalize_screenshot_audit(
        ocr_res,
        overrides=overrides,
        store_anonymized=req.store_anonymized,
        demo_flag=req.demo_flag,
        pipeline_source=pipeline_source,
    )


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for /upload-url, /audit-screenshot, and Step Functions tasks."""
    if event.get("step_action"):
        return _handle_step_function_task(event)

    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        payload = parse_json_body(event)
        if method == "POST" and path.endswith("/upload-url"):
            return build_json_response(200, handle_upload_url(payload))
        if method == "POST" and path.endswith("/audit-screenshot"):
            return build_json_response(200, handle_audit_screenshot(payload))
        return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover
        logger.exception("Unhandled error in screenshot_handler [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "Screenshot processing failed. Quote request_id for diagnostics.",
            request_id,
        )
