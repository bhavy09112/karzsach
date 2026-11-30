"""AWS Lambda handler for GET /index, DynamoDB Streams S3 export, and 5-min EventBridge aggregator."""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from lambdas.common import (
    ApiDomainError,
    build_error_response,
    build_json_response,
    get_aws_client,
    get_aws_resource,
    get_http_method_and_path,
    logger,
    new_request_id,
)
from lambdas.forensics_adapter import compute_fairness_index


def _unmarshal_ddb_stream_image(image: Dict[str, Any]) -> Dict[str, Any]:
    """Convert DynamoDB AttributeValue JSON map from Streams NEW_IMAGE into plain Python dict."""
    out: Dict[str, Any] = {}
    for key, val_map in image.items():
        if not isinstance(val_map, dict):
            continue
        if "S" in val_map:
            out[key] = val_map["S"]
        elif "N" in val_map:
            num_str = val_map["N"]
            out[key] = float(num_str) if "." in num_str else int(num_str)
        elif "BOOL" in val_map:
            out[key] = bool(val_map["BOOL"])
        elif "NULL" in val_map:
            out[key] = None
    return out


def _export_stream_records_to_s3(records: List[Dict[str, Any]]) -> int:
    """Export INSERT/MODIFY non-demo audit records to S3 Athena lake partitioned by dt=YYYY-MM-DD."""
    bucket = os.getenv("DATA_LAKE_BUCKET", "").strip()
    s3 = get_aws_client("s3")
    if not bucket or s3 is None:
        return 0

    exported = 0
    for rec in records:
        if rec.get("eventName") not in ("INSERT", "MODIFY"):
            continue
        new_img = (rec.get("dynamodb") or {}).get("NewImage")
        if not isinstance(new_img, dict):
            continue
        item = _unmarshal_ddb_stream_image(new_img)
        if bool(item.get("demo_flag", False)):
            continue
        audit_id = str(item.get("audit_id") or "")
        created_at = str(item.get("created_at") or "")
        if not audit_id:
            continue
        dt_part = created_at[:10] if len(created_at) >= 10 else "1970-01-01"
        s3_key = f"audits/dt={dt_part}/{audit_id}.json"
        s3.put_object(
            Bucket=bucket,
            Key=s3_key,
            Body=(json.dumps(item) + "\n").encode("utf-8"),
            ContentType="application/json",
        )
        exported += 1
    return exported


def _scan_all_audits() -> List[Dict[str, Any]]:
    table_name = os.getenv("AUDITS_TABLE_NAME", "").strip()
    if not table_name:
        return []
    ddb = get_aws_resource("dynamodb")
    if ddb is None:
        return []
    try:
        table = ddb.Table(table_name)
        items: List[Dict[str, Any]] = []
        resp = table.scan(Limit=500)
        items.extend(resp.get("Items", []))
        while "LastEvaluatedKey" in resp and len(items) < 2500:
            resp = table.scan(ExclusiveStartKey=resp["LastEvaluatedKey"], Limit=500)
            items.extend(resp.get("Items", []))
        return [
            {k: (float(v) if hasattr(v, "as_tuple") else v) for k, v in row.items()}
            for row in items
        ]
    except Exception as exc:  # pragma: no cover
        logger.warning("Failed to scan Audits table (%s)", type(exc).__name__)
        return []


def _write_public_index_snapshot(index_payload: Dict[str, Any]) -> None:
    bucket = os.getenv("DATA_LAKE_BUCKET", "").strip()
    s3 = get_aws_client("s3")
    if not bucket or s3 is None:
        return
    try:
        s3.put_object(
            Bucket=bucket,
            Key="index/index.json",
            Body=json.dumps(index_payload, ensure_ascii=False).encode("utf-8"),
            ContentType="application/json",
            CacheControl="public, max-age=120",
        )
    except Exception as exc:  # pragma: no cover
        logger.warning("Failed to write S3 index snapshot (%s)", type(exc).__name__)


def handle_get_index(
    stored_records: List[Dict[str, Any]],
    include_empirical: bool = True,
) -> Dict[str, Any]:
    """Compute Bharat APR Fairness Index enforcing n >= 5 suppression and demo_flag filtering."""
    return compute_fairness_index(stored_records, include_empirical=include_empirical, min_cell_size=5)


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for DynamoDB Stream lake export, 5-min schedule, and GET /index."""
    if isinstance(event.get("Records"), list):
        exported = _export_stream_records_to_s3(event["Records"])
        return {"exported_to_lake": exported}

    if event.get("source") == "aws.events" or event.get("detail-type") == "Scheduled Event":
        records = _scan_all_audits()
        snapshot = handle_get_index(records, include_empirical=True)
        _write_public_index_snapshot(snapshot)
        return {"updated_index": True, "total_real_audits": snapshot["total_real_audits"]}

    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        if method != "GET" or not path.rstrip("/").endswith("/index"):
            return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
        params = event.get("queryStringParameters") or {}
        inc_raw = str(params.get("include_empirical", "true")).lower()
        if inc_raw not in ("true", "false"):
            raise ApiDomainError(
                422,
                "VALIDATION_ERROR",
                "include_empirical must be true or false.",
                details=[{"field": "include_empirical", "issue": "invalid_boolean"}],
            )
        records = _scan_all_audits()
        return build_json_response(200, handle_get_index(records, include_empirical=(inc_raw == "true")))
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover
        logger.exception("Unhandled error in index_aggregator [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "Fairness index computation failed. Quote request_id for diagnostics.",
            request_id,
        )
