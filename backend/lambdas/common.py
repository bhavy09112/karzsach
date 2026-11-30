"""Shared Lambda utilities: Zero-PII guard, input size validation, sanitized JSON responses, and lazy AWS SDK clients."""

from __future__ import annotations

import base64
import json
import logging
import os
import re
import sys
import uuid
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Tuple

logger = logging.getLogger("karzsach")
if not logger.handlers:
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

DATA_DIR = BACKEND_ROOT / "data"
TARGET_REGION = os.getenv("TARGET_REGION", "ap-southeast-2")
API_VERSION = "2.0.0"

MAX_JSON_BODY_BYTES = 262_144  # 256 KB cap on JSON control requests
MAX_SCREENSHOT_BYTES = 5_242_880  # 5 MB cap on screenshot image uploads

RBI_DLA_PORTAL_URL = "https://www.rbi.org.in/commonman/English/Scripts/DigitalLendingApps.aspx"
RBI_CMS_URL = "https://cms.rbi.org.in"
DISCLAIMER_TEXT = (
    "KarzSach is an educational cashflow math and RBI regulatory-disclosure screening aid, "
    "not licensed financial or legal advice. Verify final terms against your signed sanction letter and official RBI circulars."
)

# Unmasked 10-char PAN (e.g. ABCDE1234F), ignoring explicit XXXXX masking tokens
_PAN_RE = re.compile(r"(?<![A-Z0-9])(?!XXXXX)[A-Z]{5}[0-9]{4}[A-Z](?![A-Z0-9])", re.IGNORECASE)
# Unmasked 12-digit Aadhaar (either 12 contiguous digits starting 2-9, or 4-4-4 grouped digits)
_AADHAAR_GROUPED_RE = re.compile(r"(?<![0-9a-fA-F-])\d{4}[\s-]\d{4}[\s-]\d{4}(?![0-9a-fA-F-])")
_AADHAAR_CONTIGUOUS_RE = re.compile(r"(?<![0-9a-fA-F-])[2-9]\d{11}(?![0-9a-fA-F-])")

_PII_SKIP_KEYS = {
    "audit_id",
    "upload_id",
    "room_id",
    "object_key",
    "disbursed_at",
    "sanction_or_renewal_date",
    "email",
    "created_at",
    "expires_at",
    "updated_at",
    "rbi_direct_check_url",
    "rbi_cms_url",
    "upload_url",
    "share_path",
}

SECURITY_HEADERS: Dict[str, str] = {
    "Content-Type": "application/json; charset=utf-8",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "geolocation=(), microphone=(), camera=()",
    "Cache-Control": "no-store",
}


class ApiDomainError(Exception):
    """Structured domain error mapped cleanly to sanitized HTTP error JSON."""

    def __init__(
        self,
        status_code: int,
        code: str,
        message: str,
        details: Optional[List[Dict[str, str]]] = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.message = message
        self.details = details or []


def new_request_id(event: Optional[Mapping[str, Any]] = None) -> str:
    """Extract AWS/HTTP request id or generate an opaque UUID-based correlation id."""
    if event:
        ctx = event.get("requestContext") or {}
        if isinstance(ctx, Mapping) and ctx.get("requestId"):
            return f"req-{ctx['requestId']}"
        headers = event.get("headers") or {}
        if isinstance(headers, Mapping):
            req_hdr = headers.get("x-request-id") or headers.get("X-Request-Id")
            if isinstance(req_hdr, str) and 4 <= len(req_hdr) <= 64:
                return req_hdr
    return f"req-{uuid.uuid4()}"


def utc_now_iso() -> str:
    """Return ISO-8601 UTC timestamp."""
    return datetime.now(timezone.utc).isoformat()


def _json_default(obj: Any) -> Any:
    if isinstance(obj, Decimal):
        if obj % 1 == 0:
            return int(obj)
        return float(obj)
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    if hasattr(obj, "dict"):
        return obj.dict()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def build_json_response(
    status_code: int,
    payload: Any,
    extra_headers: Optional[Mapping[str, str]] = None,
) -> Dict[str, Any]:
    """Build an API Gateway HTTP API v2 compatible response with security headers."""
    headers = dict(SECURITY_HEADERS)
    if extra_headers:
        headers.update(extra_headers)
    return {
        "statusCode": status_code,
        "headers": headers,
        "body": json.dumps(payload, default=_json_default, ensure_ascii=False),
    }


def build_error_payload(
    code: str,
    message: str,
    request_id: str,
    details: Optional[List[Dict[str, str]]] = None,
) -> Dict[str, Any]:
    """Consistent error envelope used across both Lambda and FastAPI handlers."""
    return {
        "error": {
            "code": code,
            "message": message,
            "request_id": request_id,
            "details": details or [],
        }
    }


def build_error_response(
    status_code: int,
    code: str,
    message: str,
    request_id: str,
    details: Optional[List[Dict[str, str]]] = None,
    extra_headers: Optional[Mapping[str, str]] = None,
) -> Dict[str, Any]:
    """Build a sanitized error HTTP response."""
    return build_json_response(
        status_code,
        build_error_payload(code, message, request_id, details),
        extra_headers=extra_headers,
    )


def parse_json_body(
    event: Mapping[str, Any],
    max_bytes: int = MAX_JSON_BODY_BYTES,
) -> Dict[str, Any]:
    """Decode and size-check an API Gateway HTTP API JSON body."""
    raw_body = event.get("body")
    if raw_body is None or raw_body == "":
        return {}
    if not isinstance(raw_body, str):
        if isinstance(raw_body, dict):
            return raw_body
        raise ApiDomainError(400, "BAD_REQUEST", "Request body must be valid JSON.")

    if event.get("isBase64Encoded"):
        try:
            raw_bytes = base64.b64decode(raw_body, validate=True)
        except Exception as exc:
            raise ApiDomainError(400, "BAD_REQUEST", "Malformed base64 request body.") from exc
    else:
        raw_bytes = raw_body.encode("utf-8")

    if len(raw_bytes) > max_bytes:
        raise ApiDomainError(
            413,
            "PAYLOAD_TOO_LARGE",
            f"Request payload exceeds maximum size of {max_bytes} bytes.",
            details=[{"field": "body", "issue": f"max_bytes_{max_bytes}"}],
        )

    try:
        parsed = json.loads(raw_bytes.decode("utf-8"))
    except json.JSONDecodeError as exc:
        raise ApiDomainError(400, "BAD_REQUEST", "Malformed JSON payload.") from exc

    if not isinstance(parsed, dict):
        raise ApiDomainError(400, "BAD_REQUEST", "JSON root must be an object.")
    return parsed


def scan_for_unmasked_pii(value: Any, field_path: str = "body") -> List[Dict[str, str]]:
    """Detect unmasked 10-char PAN or 12-digit Aadhaar strings without echoing raw PII."""
    findings: List[Dict[str, str]] = []
    if isinstance(value, Mapping):
        for key, item in value.items():
            key_str = str(key)
            if key_str in _PII_SKIP_KEYS:
                continue
            next_path = f"{field_path}.{key_str}" if field_path != "body" else key_str
            findings.extend(scan_for_unmasked_pii(item, next_path))
    elif isinstance(value, list):
        for idx, item in enumerate(value):
            findings.extend(scan_for_unmasked_pii(item, f"{field_path}[{idx}]"))
    elif isinstance(value, str):
        text = value.strip()
        if not text:
            return findings
        if _PAN_RE.search(text):
            findings.append({"field": field_path, "issue": "potential_unmasked_pan"})
        if _AADHAAR_GROUPED_RE.search(text) or _AADHAAR_CONTIGUOUS_RE.search(text):
            findings.append({"field": field_path, "issue": "potential_unmasked_aadhaar"})
    return findings


def enforce_zero_pii(payload: Any, root_field: str = "body") -> None:
    """Raise ApiDomainError(400, 'PII_DETECTED') if unmasked PAN or Aadhaar patterns exist."""
    findings = scan_for_unmasked_pii(payload, root_field)
    if findings:
        raise ApiDomainError(
            400,
            "PII_DETECTED",
            "Unmasked PAN or Aadhaar pattern detected. Scrub personal identifiers locally before submitting.",
            details=findings,
        )


def sanitize_object_key(object_key: str) -> str:
    """Validate ephemeral screenshot S3 key to prevent path traversal."""
    cleaned = (object_key or "").strip()
    if not re.fullmatch(r"screenshots/[A-Za-z0-9._-]{4,180}", cleaned) or ".." in cleaned:
        raise ApiDomainError(
            400,
            "BAD_REQUEST",
            "Invalid screenshot object_key format. Must start with 'screenshots/' and contain safe filename characters.",
            details=[{"field": "object_key", "issue": "invalid_object_key"}],
        )
    return cleaned


def validate_image_magic_bytes(raw_bytes: bytes, declared_content_type: Optional[str] = None) -> str:
    """Verify binary upload magic bytes match PNG, JPEG, or WEBP."""
    if len(raw_bytes) == 0:
        raise ApiDomainError(400, "BAD_REQUEST", "Uploaded image payload is empty.")
    if len(raw_bytes) > MAX_SCREENSHOT_BYTES:
        raise ApiDomainError(
            413,
            "PAYLOAD_TOO_LARGE",
            f"Uploaded image exceeds {MAX_SCREENSHOT_BYTES} byte limit.",
            details=[{"field": "content_length", "issue": f"max_bytes_{MAX_SCREENSHOT_BYTES}"}],
        )

    detected_mime: Optional[str] = None
    if raw_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        detected_mime = "image/png"
    elif raw_bytes.startswith(b"\xff\xd8\xff"):
        detected_mime = "image/jpeg"
    elif len(raw_bytes) >= 12 and raw_bytes[:4] == b"RIFF" and raw_bytes[8:12] == b"WEBP":
        detected_mime = "image/webp"

    if detected_mime is None:
        raise ApiDomainError(
            400,
            "BAD_REQUEST",
            "Unsupported or invalid image binary. Only PNG, JPEG, and WEBP images are accepted.",
            details=[{"field": "file", "issue": "invalid_image_magic_bytes"}],
        )

    if declared_content_type and declared_content_type != detected_mime:
        raise ApiDomainError(
            400,
            "BAD_REQUEST",
            "Uploaded image bytes do not match declared content_type.",
            details=[{"field": "content_type", "issue": "mime_mismatch"}],
        )
    return detected_mime


def get_aws_client(service_name: str, region_name: Optional[str] = None) -> Any:
    """Lazy boto3 client factory returning None cleanly when boto3 is unavailable locally."""
    try:
        import boto3  # type: ignore
    except ImportError:
        return None
    target = region_name or TARGET_REGION
    if service_name == "s3":
        try:
            from botocore.config import Config  # type: ignore

            # Virtual-hosted SigV4 endpoint avoids 307 redirects that break browser CORS preflight on PUT.
            return boto3.client(
                "s3",
                region_name=target,
                config=Config(signature_version="s3v4", s3={"addressing_style": "virtual"}),
            )
        except ImportError:
            pass
    return boto3.client(service_name, region_name=target)


def get_aws_resource(service_name: str, region_name: Optional[str] = None) -> Any:
    """Lazy boto3 resource factory returning None cleanly when boto3 is unavailable locally."""
    try:
        import boto3  # type: ignore
    except ImportError:
        return None
    return boto3.resource(service_name, region_name=region_name or TARGET_REGION)


def load_local_json(filename: str, default: Any = None) -> Any:
    """Read curated JSON data from backend/data/ if present."""
    path = DATA_DIR / filename
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def to_dynamodb_safe(value: Any) -> Any:
    """Convert floats recursively to Decimal for DynamoDB Table.put_item."""
    if isinstance(value, float):
        return Decimal(str(round(value, 6)))
    if isinstance(value, dict):
        return {k: to_dynamodb_safe(v) for k, v in value.items()}
    if isinstance(value, list):
        return [to_dynamodb_safe(v) for v in value]
    return value


def get_http_method_and_path(event: Mapping[str, Any]) -> Tuple[str, str]:
    """Extract normalized (METHOD, PATH) from API Gateway HTTP API v2 or REST v1 events."""
    req_ctx = event.get("requestContext") or {}
    http_info = req_ctx.get("http") if isinstance(req_ctx, Mapping) else None
    if isinstance(http_info, Mapping):
        method = str(http_info.get("method", "GET")).upper()
        path = str(http_info.get("path") or event.get("rawPath") or "/")
    else:
        method = str(event.get("httpMethod", "GET")).upper()
        path = str(event.get("path") or event.get("rawPath") or "/")
    return method, path
