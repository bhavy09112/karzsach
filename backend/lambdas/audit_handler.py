"""AWS Lambda handler for GET /health and POST /audit-kfs."""

from __future__ import annotations

import os
import time
from typing import Any, Callable, Dict, Mapping, Optional

from pydantic import ValidationError

from lambdas.common import (
    API_VERSION,
    TARGET_REGION,
    ApiDomainError,
    build_error_response,
    build_json_response,
    enforce_zero_pii,
    get_aws_resource,
    get_http_method_and_path,
    logger,
    new_request_id,
    parse_json_body,
    to_dynamodb_safe,
    utc_now_iso,
)
from lambdas.forensics_adapter import execute_full_audit
from lambdas.schemas import OfferAuditRequest, format_pydantic_details


def build_anonymized_audit_record(
    offer: Mapping[str, Any],
    result: Mapping[str, Any],
) -> Dict[str, Any]:
    """Construct zero-PII anonymized audit record suitable for DynamoDB Audits & Athena S3 lake."""
    math_block = result.get("math", {})
    rbi_block = result.get("rbi_compliance", {})
    prepay_block = rbi_block.get("prepayment_verdict", {})
    now_epoch = int(time.time())
    return {
        "audit_id": result["audit_id"],
        "created_at": utc_now_iso(),
        "expires_at": now_epoch + 90 * 86400,  # 90-day retention TTL
        "audit_mode": offer.get("audit_mode", "no_cost_emi"),
        "category": offer.get("category", "ecommerce_nce"),
        "lender_name": offer.get("lender_name", "Unknown"),
        "lender_tier": offer.get("lender_tier", "unknown"),
        "rate_type": offer.get("rate_type", "unknown"),
        "advertised_rate_pct": float(math_block.get("advertised_rate_pct", 0.0)),
        "true_effective_apr_pct": float(math_block.get("true_effective_apr_pct", 0.0)),
        "apr_gap_pct": float(math_block.get("apr_gap_pct", 0.0)),
        "hidden_rupee_cost": float(math_block.get("hidden_rupee_cost", 0.0)),
        "verdict_level": result.get("verdict_level", "CAUTION"),
        "kfs_violation_count": len(rbi_block.get("violations", [])),
        "prepayment_status": prepay_block.get("status", "VERIFY_LOAN_DATE"),
        "demo_flag": bool(offer.get("demo_flag", False)),
    }


def persist_audit_dynamodb(record: Mapping[str, Any]) -> bool:
    """Persist anonymized audit metric to DynamoDB Audits table when configured."""
    table_name = os.getenv("AUDITS_TABLE_NAME", "").strip()
    if not table_name:
        return False
    ddb = get_aws_resource("dynamodb")
    if ddb is None:
        return False
    try:
        table = ddb.Table(table_name)
        table.put_item(Item=to_dynamodb_safe(dict(record)))
        return True
    except Exception as exc:  # pragma: no cover - AWS runtime error path
        logger.warning("Failed to persist anonymized audit to DynamoDB: %s", type(exc).__name__)
        return False


def handle_audit_kfs(
    payload: Dict[str, Any],
    persist_fn: Optional[Callable[[Dict[str, Any]], Any]] = None,
) -> Dict[str, Any]:
    """Validate input, enforce zero-PII guard, run deterministic audit, and optionally persist."""
    enforce_zero_pii(payload)
    try:
        validated = OfferAuditRequest(**payload)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "One or more request fields failed validation.",
            details=format_pydantic_details(exc),
        ) from exc

    offer_dict = validated.model_dump()
    result = execute_full_audit(offer_dict)
    if validated.store_anonymized:
        record = build_anonymized_audit_record(offer_dict, result)
        if persist_fn is not None:
            persist_fn(record)
        else:
            persist_audit_dynamodb(record)
    return result


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for GET /health and POST /audit-kfs."""
    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        if method == "GET" and path.endswith("/health"):
            return build_json_response(
                200,
                {
                    "status": "ok",
                    "region": TARGET_REGION,
                    "mode": os.getenv("APP_MODE", "aws"),
                    "version": API_VERSION,
                },
            )
        if method == "POST" and path.endswith("/audit-kfs"):
            payload = parse_json_body(event)
            result = handle_audit_kfs(payload)
            return build_json_response(200, result)
        return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover - defensive sanitization
        logger.exception("Unhandled error in audit_handler [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "An internal processing error occurred. Quote request_id for diagnostics.",
            request_id,
        )
