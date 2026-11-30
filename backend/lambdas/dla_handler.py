"""AWS Lambda handler for GET /dla/search."""

from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

from lambdas.common import (
    ApiDomainError,
    build_error_response,
    build_json_response,
    enforce_zero_pii,
    get_aws_resource,
    get_http_method_and_path,
    logger,
    new_request_id,
)
from lambdas.forensics_adapter import search_dla_registry


def _load_dla_from_dynamodb() -> Optional[List[Dict[str, Any]]]:
    table_name = os.getenv("DLA_TABLE_NAME", "").strip()
    if not table_name:
        return None
    ddb = get_aws_resource("dynamodb")
    if ddb is None:
        return None
    try:
        table = ddb.Table(table_name)
        items: List[Dict[str, Any]] = []
        resp = table.scan(Limit=500)
        items.extend(resp.get("Items", []))
        while "LastEvaluatedKey" in resp and len(items) < 2000:
            resp = table.scan(ExclusiveStartKey=resp["LastEvaluatedKey"], Limit=500)
            items.extend(resp.get("Items", []))
        return items if items else None
    except Exception as exc:  # pragma: no cover - fall back to bundled curated JSON
        logger.warning("DLA DynamoDB scan fallback to JSON (%s)", type(exc).__name__)
        return None


def handle_dla_search(query: str, limit: int = 10) -> Dict[str, Any]:
    """Validate search query, reject PII, and search DynamoDB/JSON curated RBI DLA entries."""
    cleaned_q = (query or "").strip()
    if not cleaned_q:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Query parameter 'q' is required and cannot be empty.",
            details=[{"field": "q", "issue": "min_length_1"}],
        )
    if len(cleaned_q) > 100:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Query parameter 'q' must be 100 characters or fewer.",
            details=[{"field": "q", "issue": "max_length_100"}],
        )
    if limit < 1 or limit > 50:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Query parameter 'limit' must be between 1 and 50.",
            details=[{"field": "limit", "issue": "range_1_50"}],
        )

    enforce_zero_pii({"q": cleaned_q})
    ddb_items = _load_dla_from_dynamodb()
    return search_dla_registry(cleaned_q, limit=limit, ddb_items=ddb_items)


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for GET /dla/search."""
    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        if method != "GET" or not path.endswith("/dla/search"):
            return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
        params = event.get("queryStringParameters") or {}
        q = str(params.get("q", ""))
        raw_limit = params.get("limit", "10")
        try:
            limit = int(raw_limit)
        except (TypeError, ValueError) as exc:
            raise ApiDomainError(
                422,
                "VALIDATION_ERROR",
                "Query parameter 'limit' must be an integer.",
                details=[{"field": "limit", "issue": "invalid_integer"}],
            ) from exc
        return build_json_response(200, handle_dla_search(q, limit=limit))
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover
        logger.exception("Unhandled error in dla_handler [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "DLA registry search failed. Quote request_id for diagnostics.",
            request_id,
        )
