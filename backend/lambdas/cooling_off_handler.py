"""AWS Lambda handler for POST /cooling-off (RBI/2025-26/36 clock, .ics export, EventBridge Scheduler -> SES)."""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import uuid
from typing import Any, Dict, Optional

from pydantic import ValidationError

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
)
from lambdas.schemas import CoolingOffRequest, format_pydantic_details

IST_TZ = dt.timezone(dt.timedelta(hours=5, minutes=30))
COOLING_OFF_RULE_CITE = "RBI/2025-26/36 (Ch. III, Para 10)"


def _parse_disbursed_datetime(disbursed_at: str) -> dt.datetime:
    cleaned = disbursed_at.strip()
    if len(cleaned) == 10:
        d = dt.date.fromisoformat(cleaned)
        return dt.datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=IST_TZ)
    parsed = dt.datetime.fromisoformat(cleaned.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=IST_TZ)
    return parsed.astimezone(IST_TZ)


def _escape_ics_text(value: str) -> str:
    return value.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def build_ics_calendar(
    audit_id: str,
    lender_name: str,
    deadline_dt: dt.datetime,
    reminder_dt: dt.datetime,
) -> str:
    """Build RFC 5545 compliant .ics calendar reminder 12 hours prior to cooling-off expiry."""
    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    start_utc = reminder_dt.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    end_utc = deadline_dt.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    uid = f"karzsach-{re.sub(r'[^A-Za-z0-9_-]', '', audit_id)}-{uuid.uuid4().hex[:8]}@karzsach.local"
    summary = _escape_ics_text(f"KarzSach Cooling-Off Exit Deadline: {lender_name}")
    description = _escape_ics_text(
        f"Mandatory {COOLING_OFF_RULE_CITE} cooling-off period for audit {audit_id} ({lender_name}) ends at "
        f"{deadline_dt.isoformat()}. Repay principal + proportionate APR to exit without foreclosure penalty."
    )
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//KarzSach v2//RBI Cooling-Off Clock//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{now_utc}",
        f"DTSTART:{start_utc}",
        f"DTEND:{end_utc}",
        f"SUMMARY:{summary}",
        f"DESCRIPTION:{description}",
        "BEGIN:VALARM",
        "TRIGGER:-PT12H",
        "ACTION:DISPLAY",
        f"DESCRIPTION:{summary}",
        "END:VALARM",
        "END:VEVENT",
        "END:VCALENDAR",
        "",
    ]
    return "\r\n".join(lines)


def _schedule_eventbridge_reminder(
    audit_id: str,
    lender_name: str,
    email: str,
    deadline_dt: dt.datetime,
    reminder_dt: dt.datetime,
) -> tuple[bool, Optional[str]]:
    role_arn = os.getenv("SCHEDULER_ROLE_ARN", "").strip()
    fn_arn = os.getenv("COOLING_OFF_FUNCTION_ARN", "").strip()
    if not role_arn or not fn_arn:
        return False, None

    now_utc = dt.datetime.now(dt.timezone.utc)
    reminder_utc = reminder_dt.astimezone(dt.timezone.utc)
    if reminder_utc <= now_utc + dt.timedelta(minutes=1):
        # Avoid EventBridge ValidationException on past timestamps
        return False, None

    scheduler = get_aws_client("scheduler")
    if scheduler is None:
        return False, None

    safe_audit = re.sub(r"[^A-Za-z0-9_-]", "", audit_id)[:24]
    schedule_name = f"karzsach-cool-{safe_audit}-{uuid.uuid4().hex[:6]}"
    at_expr = f"at({reminder_utc.strftime('%Y-%m-%dT%H:%M:%S')})"
    target_payload = {
        "action": "send_cooling_off_email",
        "audit_id": audit_id,
        "lender_name": lender_name,
        "email": email,
        "deadline_iso": deadline_dt.isoformat(),
    }
    try:
        scheduler.create_schedule(
            Name=schedule_name,
            ScheduleExpression=at_expr,
            FlexibleTimeWindow={"Mode": "OFF"},
            ActionAfterCompletion="DELETE",
            Target={
                "Arn": fn_arn,
                "RoleArn": role_arn,
                "Input": json.dumps(target_payload),
            },
        )
        return True, schedule_name
    except Exception as exc:  # pragma: no cover - AWS scheduler fallback to .ics
        logger.warning("EventBridge Scheduler create_schedule fallback (%s)", type(exc).__name__)
        return False, None


def _send_ses_reminder(event: Dict[str, Any]) -> Dict[str, Any]:
    ses = get_aws_client("ses")
    from_email = os.getenv("SES_FROM_EMAIL", "").strip()
    to_email = str(event.get("email") or "").strip()
    if ses is None or not from_email or not to_email:
        return {"sent": False, "reason": "ses_not_configured"}

    lender_name = str(event.get("lender_name") or "Lender")
    deadline_iso = str(event.get("deadline_iso") or "")
    audit_id = str(event.get("audit_id") or "")
    subject = f"[KarzSach] Cooling-Off Exit Reminder ({lender_name})"
    body = (
        f"Reminder under {COOLING_OFF_RULE_CITE}:\n\n"
        f"Your digital loan cooling-off window for {lender_name} (Audit ID: {audit_id}) expires at {deadline_iso}.\n"
        "You have the statutory right to exit by repaying principal plus proportionate APR without foreclosure penalty.\n\n"
        "-- KarzSach v2 (Educational RBI disclosure aid)"
    )
    try:
        ses.send_email(
            Source=from_email,
            Destination={"ToAddresses": [to_email]},
            Message={
                "Subject": {"Data": subject, "Charset": "UTF-8"},
                "Body": {"Text": {"Data": body, "Charset": "UTF-8"}},
            },
        )
        return {"sent": True}
    except Exception as exc:  # pragma: no cover - SES sandbox unverified guard
        logger.warning("SES send_email skipped (%s)", type(exc).__name__)
        return {"sent": False, "reason": type(exc).__name__}


def handle_cooling_off(payload: Dict[str, Any], allow_aws_scheduler: bool = True) -> Dict[str, Any]:
    """Compute cooling-off deadline, generate .ics, and schedule EventBridge reminder if enabled."""
    enforce_zero_pii(payload)
    try:
        req = CoolingOffRequest(**payload)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Invalid cooling-off request.",
            details=format_pydantic_details(exc),
        ) from exc

    try:
        disbursed_dt = _parse_disbursed_datetime(req.disbursed_at)
    except ValueError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Invalid disbursed_at date format.",
            details=[{"field": "disbursed_at", "issue": "invalid_iso_date"}],
        ) from exc

    deadline_dt = disbursed_dt + dt.timedelta(days=req.cooling_off_days)
    reminder_dt = deadline_dt - dt.timedelta(hours=12)
    now_ist = dt.datetime.now(IST_TZ)
    hours_remaining = round(max(0.0, (deadline_dt - now_ist).total_seconds() / 3600.0), 2)

    ses_scheduled = False
    schedule_name: Optional[str] = None
    if allow_aws_scheduler and req.email:
        ses_scheduled, schedule_name = _schedule_eventbridge_reminder(
            req.audit_id,
            req.lender_name,
            req.email,
            deadline_dt,
            reminder_dt,
        )

    ics_content = build_ics_calendar(req.audit_id, req.lender_name, deadline_dt, reminder_dt)
    safe_id = re.sub(r"[^A-Za-z0-9_-]", "", req.audit_id) or "audit"
    return {
        "audit_id": req.audit_id,
        "lender_name": req.lender_name,
        "rule_cite": COOLING_OFF_RULE_CITE,
        "deadline_iso": deadline_dt.isoformat(),
        "reminder_iso": reminder_dt.isoformat(),
        "hours_remaining": hours_remaining,
        "ses_scheduled": ses_scheduled,
        "schedule_name": schedule_name,
        "ics_filename": f"karzsach-cooling-off-{safe_id}.ics",
        "ics_content": ics_content,
    }


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for POST /cooling-off and EventBridge Scheduler SES delivery."""
    if event.get("action") == "send_cooling_off_email":
        return _send_ses_reminder(event)

    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        if method != "POST" or not path.rstrip("/").endswith("/cooling-off"):
            return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
        payload = parse_json_body(event)
        return build_json_response(200, handle_cooling_off(payload, allow_aws_scheduler=True))
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover
        logger.exception("Unhandled error in cooling_off_handler [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "Cooling-off scheduling failed. Quote request_id for diagnostics.",
            request_id,
        )
