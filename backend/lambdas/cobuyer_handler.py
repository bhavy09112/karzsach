"""AWS Lambda handler for 24h-TTL Co-Buyer Second-Opinion rooms and AppSync push."""

from __future__ import annotations

import datetime as dt
import json
import os
import secrets
import time
import urllib.request
from typing import Any, Dict, List, Mapping, Optional

from pydantic import ValidationError

from lambdas.common import (
    ApiDomainError,
    _json_default,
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
from lambdas.schemas import (
    CoBuyerCreateRequest,
    CoBuyerRespondRequest,
    format_pydantic_details,
    validate_room_id,
)

ROOM_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
ROOM_TTL_SECONDS = 86400  # 24 hours


def generate_room_id(length: int = 6) -> str:
    """Generate an unambiguous 6-character alphanumeric Co-Buyer room code."""
    return "".join(secrets.choice(ROOM_ALPHABET) for _ in range(length))


def _push_appsync_update(room: Mapping[str, Any], latest_resp: Optional[Mapping[str, Any]] = None) -> bool:
    """Push real-time room state to AWS AppSync GraphQL subscription (<1s delivery)."""
    url = os.getenv("APPSYNC_URL", "").strip()
    api_key = os.getenv("APPSYNC_API_KEY", "").strip()
    if not url or not api_key:
        return False

    summary = room.get("summary") or {}
    mutation = """
    mutation PublishRoomUpdate($input: PublishRoomUpdateInput!) {
      publishRoomUpdate(input: $input) {
        room_id
        status
        latest_decision
        updated_at
      }
    }
    """
    variables = {
        "input": {
            "room_id": room["room_id"],
            "audit_id": room["audit_id"],
            "sender_label": room["sender_label"],
            "status": room["status"],
            "latest_decision": room.get("latest_decision"),
            "decision": latest_resp.get("decision") if latest_resp else None,
            "note": latest_resp.get("note") if latest_resp else None,
            "responder_label": latest_resp.get("responder_label") if latest_resp else None,
            "responded_at": latest_resp.get("responded_at") if latest_resp else None,
            "summary": {
                "lender_name": summary.get("lender_name"),
                "advertised_rate_pct": summary.get("advertised_rate_pct"),
                "true_effective_apr_pct": summary.get("true_effective_apr_pct"),
                "hidden_rupee_cost": summary.get("hidden_rupee_cost"),
                "verdict_level": summary.get("verdict_level"),
                "headline_en": summary.get("headline_en"),
            },
            "expires_at": room["expires_at"],
            "updated_at": room.get("updated_at") or utc_now_iso(),
        }
    }
    body = json.dumps({"query": mutation, "variables": variables}, default=_json_default).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "x-api-key": api_key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            return 200 <= resp.status < 300
    except Exception as exc:  # pragma: no cover - AppSync fallback to polling
        logger.warning("AppSync GraphQL push skipped (%s)", type(exc).__name__)
        return False


def _room_from_ddb_item(item: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "room_id": str(item["room_id"]),
        "share_path": f"/room/{item['room_id']}",
        "expires_at": str(item.get("expires_at_iso") or utc_now_iso()),
        "created_at": str(item.get("created_at") or utc_now_iso()),
        "updated_at": str(item.get("updated_at") or item.get("created_at") or utc_now_iso()),
        "status": str(item.get("status") or "WAITING_SECOND_OPINION"),
        "latest_decision": item.get("latest_decision"),
        "sender_label": str(item.get("sender_label") or "Borrower"),
        "audit_id": str(item.get("audit_id") or ""),
        "summary": dict(item.get("summary") or {}),
        "responses": list(item.get("responses") or []),
    }


def _get_ddb_table():
    table_name = os.getenv("COBUYER_TABLE_NAME", "").strip()
    if not table_name:
        return None
    ddb = get_aws_resource("dynamodb")
    return ddb.Table(table_name) if ddb is not None else None


def create_room_record(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate and construct a 24h-TTL Co-Buyer room dict."""
    enforce_zero_pii(payload)
    try:
        req = CoBuyerCreateRequest(**payload)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Invalid Co-Buyer room request.",
            details=format_pydantic_details(exc),
        ) from exc

    now = dt.datetime.now(dt.timezone.utc)
    expires_dt = now + dt.timedelta(seconds=ROOM_TTL_SECONDS)
    room_id = generate_room_id()
    room = {
        "room_id": room_id,
        "share_path": f"/room/{room_id}",
        "expires_at": expires_dt.isoformat(),
        "created_at": now.isoformat(),
        "updated_at": now.isoformat(),
        "status": "WAITING_SECOND_OPINION",
        "latest_decision": None,
        "sender_label": req.sender_label.strip(),
        "audit_id": req.audit_id.strip(),
        "summary": req.summary,
        "responses": [],
    }
    return room


def apply_room_response(room: Dict[str, Any], payload: Dict[str, Any]) -> tuple[Dict[str, Any], Dict[str, Any]]:
    """Validate Co-Buyer response and append it immutably to a copy of room state."""
    enforce_zero_pii(payload)
    try:
        req = CoBuyerRespondRequest(**payload)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Invalid Co-Buyer response payload.",
            details=format_pydantic_details(exc),
        ) from exc

    now_iso = utc_now_iso()
    entry = {
        "decision": req.decision,
        "note": req.note.strip(),
        "responder_label": req.responder_label.strip(),
        "responded_at": now_iso,
    }
    updated = dict(room)
    responses: List[Dict[str, Any]] = list(room.get("responses") or [])
    responses.append(entry)
    updated["responses"] = responses
    updated["status"] = "RESPONDED"
    updated["latest_decision"] = req.decision
    updated["updated_at"] = now_iso
    return updated, entry


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for /co-buyer/room endpoints."""
    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        table = _get_ddb_table()
        if table is None:
            raise ApiDomainError(500, "INTERNAL_ERROR", "CoBuyer storage table is not configured.")

        if method == "POST" and path.rstrip("/").endswith("/co-buyer/room"):
            payload = parse_json_body(event)
            room = create_room_record(payload)
            ttl_epoch = int(time.time()) + ROOM_TTL_SECONDS
            ddb_item = dict(room)
            ddb_item["expires_at_iso"] = room["expires_at"]
            ddb_item["expires_at"] = ttl_epoch
            table.put_item(Item=to_dynamodb_safe(ddb_item))
            _push_appsync_update(room)
            return build_json_response(201, room, extra_headers={"Location": f"/co-buyer/room/{room['room_id']}"})

        path_params = event.get("pathParameters") or {}
        raw_room_id = path_params.get("room_id")
        if not raw_room_id:
            parts = [p for p in path.split("/") if p]
            if "room" in parts:
                idx = parts.index("room")
                if idx + 1 < len(parts):
                    raw_room_id = parts[idx + 1]

        room_id = validate_room_id(str(raw_room_id or ""))

        if method == "GET" and not path.rstrip("/").endswith("/respond"):
            resp = table.get_item(Key={"room_id": room_id})
            item = resp.get("Item")
            if not item or int(item.get("expires_at", 0)) < int(time.time()):
                raise ApiDomainError(404, "NOT_FOUND", "Co-buyer room not found or expired.")
            return build_json_response(200, _room_from_ddb_item(item))

        if method == "POST" and path.rstrip("/").endswith("/respond"):
            resp = table.get_item(Key={"room_id": room_id})
            item = resp.get("Item")
            if not item or int(item.get("expires_at", 0)) < int(time.time()):
                raise ApiDomainError(404, "NOT_FOUND", "Co-buyer room not found or expired.")
            payload = parse_json_body(event)
            current_room = _room_from_ddb_item(item)
            updated_room, latest_entry = apply_room_response(current_room, payload)
            ddb_item = dict(updated_room)
            ddb_item["expires_at_iso"] = updated_room["expires_at"]
            ddb_item["expires_at"] = int(item.get("expires_at", int(time.time()) + ROOM_TTL_SECONDS))
            table.put_item(Item=to_dynamodb_safe(ddb_item))
            _push_appsync_update(updated_room, latest_resp=latest_entry)
            return build_json_response(200, updated_room)

        return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover
        logger.exception("Unhandled error in cobuyer_handler [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "Co-buyer operation failed. Quote request_id for diagnostics.",
            request_id,
        )
