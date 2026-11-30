"""KarzSach v2 Local FastAPI Development Server (mirrors AWS API Gateway + Lambda contract on :8000).

Provides:
- SQLite persistence (backend/.local_data/karzsach.db) for anonymized audits & 24h-TTL Co-Buyer rooms
- Local screenshot upload store (PUT /local-upload/{object_key}) with magic-byte & size checks
- Server-Sent Events (GET /co-buyer/room/{room_id}/stream) for live <1s dual-phone demo
- Local Hindi TTS audio fallback (GET/POST /tts/hindi) via edge-tts (hi-IN-SwaraNeural) + offline MP3 fallback
- Strict CORS, security headers, zero-PII guard, payload caps, and sanitized error responses
"""

from __future__ import annotations

import asyncio
import datetime as dt
import hashlib
import json
import os
import sqlite3
import sys
import time
import uuid
from collections import defaultdict, deque
from pathlib import Path
from typing import Any, AsyncGenerator, Deque, Dict, List, Optional

from fastapi import APIRouter, FastAPI, Query, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import ValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

BACKEND_ROOT = Path(__file__).resolve().parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from lambdas.audit_handler import build_anonymized_audit_record, handle_audit_kfs  # noqa: E402
from lambdas.cobuyer_handler import ROOM_TTL_SECONDS, apply_room_response, create_room_record  # noqa: E402
from lambdas.common import (  # noqa: E402
    API_VERSION,
    MAX_JSON_BODY_BYTES,
    MAX_SCREENSHOT_BYTES,
    TARGET_REGION,
    ApiDomainError,
    build_error_payload,
    enforce_zero_pii,
    logger,
    sanitize_object_key,
    validate_image_magic_bytes,
)
from lambdas.cooling_off_handler import handle_cooling_off  # noqa: E402
from lambdas.dla_handler import handle_dla_search  # noqa: E402
from lambdas.index_aggregator import handle_get_index  # noqa: E402
from lambdas.schemas import TtsRequest, format_pydantic_details, validate_room_id  # noqa: E402
from lambdas.tts_handler import TTS_PRESETS  # noqa: E402
from lambdas.screenshot_handler import handle_audit_screenshot, handle_upload_url  # noqa: E402

DEFAULT_LOCAL_DATA_DIR = BACKEND_ROOT / ".local_data"


# Minimal valid MPEG-1 Layer III silent frame fallback (~26ms MP3) used only when offline/edge-tts unreachable
_MINIMAL_MP3_FRAME = (
    b"\xff\xfb\x90\x00" + b"\x00" * 413
) * 4

LOCAL_SECURITY_HEADERS: Dict[str, str] = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "geolocation=(), microphone=(), camera=()",
}


class LocalSqliteStore:
    """Thread-safe parameterized SQLite persistence for local dev & contract testing."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=10.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS audits (
                    audit_id TEXT PRIMARY KEY,
                    created_at TEXT NOT NULL,
                    audit_mode TEXT NOT NULL,
                    category TEXT NOT NULL,
                    lender_name TEXT NOT NULL,
                    lender_tier TEXT NOT NULL,
                    rate_type TEXT NOT NULL,
                    advertised_rate_pct REAL NOT NULL,
                    true_effective_apr_pct REAL NOT NULL,
                    apr_gap_pct REAL NOT NULL,
                    hidden_rupee_cost REAL NOT NULL,
                    verdict_level TEXT NOT NULL,
                    kfs_violation_count INTEGER NOT NULL,
                    prepayment_status TEXT NOT NULL,
                    demo_flag INTEGER NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS co_buyer_rooms (
                    room_id TEXT PRIMARY KEY,
                    audit_id TEXT NOT NULL,
                    sender_label TEXT NOT NULL,
                    status TEXT NOT NULL,
                    latest_decision TEXT,
                    summary_json TEXT NOT NULL,
                    responses_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    expires_at_iso TEXT NOT NULL,
                    expires_at_epoch INTEGER NOT NULL
                )
                """
            )
            conn.commit()

    def insert_audit(self, record: Dict[str, Any]) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO audits (
                    audit_id, created_at, audit_mode, category, lender_name, lender_tier,
                    rate_type, advertised_rate_pct, true_effective_apr_pct, apr_gap_pct,
                    hidden_rupee_cost, verdict_level, kfs_violation_count, prepayment_status, demo_flag
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record["audit_id"],
                    record["created_at"],
                    record["audit_mode"],
                    record["category"],
                    record["lender_name"],
                    record["lender_tier"],
                    record["rate_type"],
                    float(record["advertised_rate_pct"]),
                    float(record["true_effective_apr_pct"]),
                    float(record["apr_gap_pct"]),
                    float(record["hidden_rupee_cost"]),
                    record["verdict_level"],
                    int(record["kfs_violation_count"]),
                    record["prepayment_status"],
                    1 if record.get("demo_flag") else 0,
                ),
            )
            conn.commit()

    def list_all_audits(self) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM audits ORDER BY created_at DESC"
            ).fetchall()
        return [
            {
                "audit_id": row["audit_id"],
                "created_at": row["created_at"],
                "audit_mode": row["audit_mode"],
                "category": row["category"],
                "lender_name": row["lender_name"],
                "lender_tier": row["lender_tier"],
                "rate_type": row["rate_type"],
                "advertised_rate_pct": float(row["advertised_rate_pct"]),
                "true_effective_apr_pct": float(row["true_effective_apr_pct"]),
                "apr_gap_pct": float(row["apr_gap_pct"]),
                "hidden_rupee_cost": float(row["hidden_rupee_cost"]),
                "verdict_level": row["verdict_level"],
                "kfs_violation_count": int(row["kfs_violation_count"]),
                "prepayment_status": row["prepayment_status"],
                "demo_flag": bool(row["demo_flag"]),
            }
            for row in rows
        ]

    def save_room(self, room: Dict[str, Any], expires_epoch: Optional[int] = None) -> None:
        ttl_epoch = expires_epoch if expires_epoch is not None else int(time.time()) + ROOM_TTL_SECONDS
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO co_buyer_rooms (
                    room_id, audit_id, sender_label, status, latest_decision,
                    summary_json, responses_json, created_at, updated_at,
                    expires_at_iso, expires_at_epoch
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    room["room_id"],
                    room["audit_id"],
                    room["sender_label"],
                    room["status"],
                    room.get("latest_decision"),
                    json.dumps(room.get("summary") or {}),
                    json.dumps(room.get("responses") or []),
                    room["created_at"],
                    room["updated_at"],
                    room["expires_at"],
                    ttl_epoch,
                ),
            )
            conn.commit()

    def get_room(self, room_id: str) -> Optional[Dict[str, Any]]:
        now_epoch = int(time.time())
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM co_buyer_rooms WHERE room_id = ?",
                (room_id,),
            ).fetchone()
            if row is None:
                return None
            if int(row["expires_at_epoch"]) < now_epoch:
                conn.execute("DELETE FROM co_buyer_rooms WHERE room_id = ?", (room_id,))
                conn.commit()
                return None
        return {
            "room_id": row["room_id"],
            "share_path": f"/room/{row['room_id']}",
            "expires_at": row["expires_at_iso"],
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
            "status": row["status"],
            "latest_decision": row["latest_decision"],
            "sender_label": row["sender_label"],
            "audit_id": row["audit_id"],
            "summary": json.loads(row["summary_json"]),
            "responses": json.loads(row["responses_json"]),
        }


class SseRoomBroker:
    """In-memory pub/sub broker pushing instant SSE updates to connected Co-Buyer browsers."""

    def __init__(self) -> None:
        self._subscribers: Dict[str, List[asyncio.Queue[Dict[str, Any]]]] = defaultdict(list)

    def subscribe(self, room_id: str) -> asyncio.Queue[Dict[str, Any]]:
        q: asyncio.Queue[Dict[str, Any]] = asyncio.Queue(maxsize=20)
        self._subscribers[room_id].append(q)
        return q

    def unsubscribe(self, room_id: str, q: asyncio.Queue[Dict[str, Any]]) -> None:
        subs = self._subscribers.get(room_id)
        if not subs:
            return
        if q in subs:
            subs.remove(q)
        if not subs:
            self._subscribers.pop(room_id, None)

    async def publish(self, room_id: str, room_payload: Dict[str, Any]) -> None:
        for q in list(self._subscribers.get(room_id, [])):
            try:
                q.put_nowait(room_payload)
            except asyncio.QueueFull:
                pass


class SlidingWindowRateLimiter:
    """Simple sliding-window IP limiter protecting local endpoints from burst abuse."""

    def __init__(self, max_per_minute: int = 180) -> None:
        self.max_per_minute = max_per_minute
        self._hits: Dict[str, Deque[float]] = defaultdict(deque)

    def check(self, client_key: str) -> tuple[bool, int]:
        if self.max_per_minute <= 0:
            return True, 0
        now = time.monotonic()
        cutoff = now - 60.0
        bucket = self._hits[client_key]
        while bucket and bucket[0] < cutoff:
            bucket.popleft()
        if len(bucket) >= self.max_per_minute:
            retry_after = max(1, int(60 - (now - bucket[0])))
            return False, retry_after
        bucket.append(now)
        return True, 0


async def _synthesize_hindi_mp3(text: str, cache_dir: Path) -> bytes:
    """Generate Hindi MP3 via edge-tts (hi-IN-SwaraNeural) with local disk cache & offline fallback."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]
    cached_file = cache_dir / f"{digest}.mp3"
    if cached_file.exists() and cached_file.stat().st_size > 0:
        return cached_file.read_bytes()

    try:
        import edge_tts  # type: ignore

        communicate = edge_tts.Communicate(text=text, voice="hi-IN-SwaraNeural")
        chunks: List[bytes] = []
        async for chunk in communicate.stream():
            if chunk.get("type") == "audio" and chunk.get("data"):
                chunks.append(chunk["data"])
        audio_bytes = b"".join(chunks)
        if audio_bytes:
            cached_file.write_bytes(audio_bytes)
            return audio_bytes
    except Exception as exc:
        logger.warning("edge-tts synthesis fallback to cached/silent MP3 (%s)", type(exc).__name__)

    return _MINIMAL_MP3_FRAME


def _read_local_screenshot_text(upload_dir: Path, object_key: str) -> str:
    """Read uploaded screenshot metadata/OCR locally if available."""
    safe_key = sanitize_object_key(object_key)
    rel = safe_key.replace("screenshots/", "", 1)
    file_path = (upload_dir / rel).resolve()
    if not str(file_path).startswith(str(upload_dir.resolve())) or not file_path.exists():
        raise ApiDomainError(
            404,
            "NOT_FOUND",
            "Uploaded screenshot object_key was not found in local upload store.",
            details=[{"field": "object_key", "issue": "object_not_found"}],
        )
    sidecar = file_path.with_suffix(".txt")
    if sidecar.exists():
        return sidecar.read_text(encoding="utf-8")
    return ""


def create_app(
    db_path: Optional[Path] = None,
    upload_dir: Optional[Path] = None,
    tts_cache_dir: Optional[Path] = None,
    rate_limit_per_min: Optional[int] = None,
) -> FastAPI:
    """Application factory creating an isolated FastAPI instance."""
    data_root = DEFAULT_LOCAL_DATA_DIR
    resolved_db = db_path or (data_root / "karzsach.db")
    resolved_uploads = upload_dir or (data_root / "uploads")
    resolved_tts = tts_cache_dir or (data_root / "tts_cache")
    resolved_uploads.mkdir(parents=True, exist_ok=True)
    resolved_tts.mkdir(parents=True, exist_ok=True)

    limit_val = (
        rate_limit_per_min
        if rate_limit_per_min is not None
        else int(os.getenv("KARZSACH_RATE_LIMIT_PER_MIN", "180"))
    )

    store = LocalSqliteStore(resolved_db)
    broker = SseRoomBroker()
    limiter = SlidingWindowRateLimiter(max_per_minute=limit_val)

    app = FastAPI(
        title="KarzSach v2 Local API",
        version=API_VERSION,
        description="Local FastAPI mirror of KarzSach v2 AWS Serverless API.",
    )
    app.state.store = store
    app.state.broker = broker
    app.state.limiter = limiter
    app.state.upload_dir = resolved_uploads
    app.state.tts_cache_dir = resolved_tts

    allowed_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ]
    extra_origin = os.getenv("ALLOWED_ORIGIN", "").strip()
    if extra_origin and extra_origin not in allowed_origins:
        allowed_origins.append(extra_origin)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "PUT", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization", "X-Request-Id"],
    )

    @app.middleware("http")
    async def security_and_limits_middleware(request: Request, call_next: Any) -> Response:
        req_id = request.headers.get("X-Request-Id") or f"req-{uuid.uuid4()}"
        request.state.request_id = req_id

        # Rate limit check (ignore OPTIONS preflight)
        if request.method != "OPTIONS":
            client_ip = request.client.host if request.client else "local"
            allowed, retry_after = limiter.check(client_ip)
            if not allowed:
                resp = JSONResponse(
                    status_code=429,
                    content=build_error_payload(
                        "RATE_LIMITED",
                        "Request rate limit exceeded. Please retry shortly.",
                        req_id,
                    ),
                    headers={"Retry-After": str(retry_after)},
                )
                for hk, hv in LOCAL_SECURITY_HEADERS.items():
                    resp.headers[hk] = hv
                return resp

        # Enforce request body limits cleanly before route parsing
        max_allowed = (
            MAX_SCREENSHOT_BYTES
            if request.url.path.startswith("/local-upload/")
            else MAX_JSON_BODY_BYTES
        )
        content_len = request.headers.get("content-length")
        if content_len:
            try:
                if int(content_len) > max_allowed:
                    resp = JSONResponse(
                        status_code=413,
                        content=build_error_payload(
                            "PAYLOAD_TOO_LARGE",
                            f"Request body exceeds maximum allowed {max_allowed} bytes.",
                            req_id,
                            details=[{"field": "body", "issue": f"max_bytes_{max_allowed}"}],
                        ),
                    )
                    for hk, hv in LOCAL_SECURITY_HEADERS.items():
                        resp.headers[hk] = hv
                    return resp
            except ValueError:
                pass

        response = await call_next(request)
        for hk, hv in LOCAL_SECURITY_HEADERS.items():
            response.headers.setdefault(hk, hv)
        response.headers.setdefault("X-Request-Id", req_id)
        return response

    @app.exception_handler(ApiDomainError)
    async def domain_error_handler(request: Request, exc: ApiDomainError) -> JSONResponse:
        req_id = getattr(request.state, "request_id", f"req-{uuid.uuid4()}")
        return JSONResponse(
            status_code=exc.status_code,
            content=build_error_payload(exc.code, exc.message, req_id, exc.details),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
        req_id = getattr(request.state, "request_id", f"req-{uuid.uuid4()}")
        return JSONResponse(
            status_code=422,
            content=build_error_payload(
                "VALIDATION_ERROR",
                "One or more request fields failed validation.",
                req_id,
                format_pydantic_details(exc),
            ),
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_error_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
        req_id = getattr(request.state, "request_id", f"req-{uuid.uuid4()}")
        code_map = {400: "BAD_REQUEST", 404: "NOT_FOUND", 413: "PAYLOAD_TOO_LARGE", 422: "VALIDATION_ERROR"}
        return JSONResponse(
            status_code=exc.status_code,
            content=build_error_payload(
                code_map.get(exc.status_code, "BAD_REQUEST"),
                str(exc.detail) if exc.status_code < 500 else "Internal server error.",
                req_id,
            ),
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
        req_id = getattr(request.state, "request_id", f"req-{uuid.uuid4()}")
        logger.exception("Unhandled FastAPI exception [%s]: %s", req_id, type(exc).__name__)
        return JSONResponse(
            status_code=500,
            content=build_error_payload(
                "INTERNAL_ERROR",
                "An internal error occurred. Quote request_id for diagnostics.",
                req_id,
            ),
        )

    async def _read_json_object(request: Request) -> Dict[str, Any]:
        raw = await request.body()
        if len(raw) > MAX_JSON_BODY_BYTES:
            raise ApiDomainError(
                413,
                "PAYLOAD_TOO_LARGE",
                f"Request body exceeds maximum allowed {MAX_JSON_BODY_BYTES} bytes.",
                details=[{"field": "body", "issue": f"max_bytes_{MAX_JSON_BODY_BYTES}"}],
            )
        if not raw:
            return {}
        try:
            parsed = json.loads(raw.decode("utf-8"))
        except Exception as exc:
            raise ApiDomainError(400, "BAD_REQUEST", "Malformed JSON request body.") from exc
        if not isinstance(parsed, dict):
            raise ApiDomainError(400, "BAD_REQUEST", "JSON root must be an object.")
        return parsed

    router = APIRouter()

    @router.get("/health")
    async def health() -> Dict[str, str]:
        return {
            "status": "ok",
            "region": TARGET_REGION,
            "mode": "local",
            "version": API_VERSION,
        }

    @router.post("/upload-url")
    async def upload_url(request: Request) -> Dict[str, Any]:
        payload = await _read_json_object(request)
        res = handle_upload_url(payload)
        base = str(request.base_url).rstrip("/")
        if res["upload_url"].startswith("http://localhost:8000/local-upload/"):
            res["upload_url"] = f"{base}/local-upload/{res['object_key']}"
        return res

    @router.put("/local-upload/{object_key:path}")
    async def local_upload(object_key: str, request: Request) -> Dict[str, Any]:
        safe_key = sanitize_object_key(object_key)
        raw_bytes = await request.body()
        declared_ct = request.headers.get("content-type")
        detected_mime = validate_image_magic_bytes(raw_bytes, declared_content_type=declared_ct)
        rel_name = safe_key.replace("screenshots/", "", 1)
        dest = (resolved_uploads / rel_name).resolve()
        if not str(dest).startswith(str(resolved_uploads.resolve())):
            raise ApiDomainError(400, "BAD_REQUEST", "Invalid upload destination.")
        dest.write_bytes(raw_bytes)
        return {
            "status": "uploaded",
            "object_key": safe_key,
            "bytes": len(raw_bytes),
            "content_type": detected_mime,
        }

    @router.post("/audit-screenshot")
    async def audit_screenshot(request: Request) -> Dict[str, Any]:
        payload = await _read_json_object(request)
        res = handle_audit_screenshot(
            payload,
            local_ocr_reader=lambda key: _read_local_screenshot_text(resolved_uploads, key),
        )
        if payload.get("store_anonymized") and res.get("audit"):
            extracted = res.get("extracted") or {}
            overrides = payload.get("overrides") or {}
            offer_stub = {
                "audit_mode": "no_cost_emi",
                "category": overrides.get("category") or "ecommerce_nce",
                "lender_name": extracted.get("lender_name") or "Unknown Lender",
                "lender_tier": "unknown",
                "rate_type": "fixed",
                "demo_flag": bool(payload.get("demo_flag", False)),
            }
            store.insert_audit(build_anonymized_audit_record(offer_stub, res["audit"]))
        return res

    @router.post("/audit-kfs")
    async def audit_kfs(request: Request) -> Dict[str, Any]:
        payload = await _read_json_object(request)
        return handle_audit_kfs(payload, persist_fn=store.insert_audit)

    @router.get("/dla/search")
    async def dla_search(
        q: str = Query(default="", description="App, LSP, or Regulated Entity name"),
        limit: int = Query(default=10),
    ) -> Dict[str, Any]:
        return handle_dla_search(q, limit=limit)

    @router.post("/co-buyer/room", status_code=201)
    async def create_cobuyer_room(request: Request, response: Response) -> Dict[str, Any]:
        payload = await _read_json_object(request)
        room = create_room_record(payload)
        store.save_room(room)
        response.headers["Location"] = f"/co-buyer/room/{room['room_id']}"
        return room

    @router.get("/co-buyer/room/{room_id}")
    async def get_cobuyer_room(room_id: str) -> Dict[str, Any]:
        cleaned_id = validate_room_id(room_id)
        room = store.get_room(cleaned_id)
        if room is None:
            raise ApiDomainError(404, "NOT_FOUND", "Co-buyer room not found or expired.")
        return room

    @router.post("/co-buyer/room/{room_id}/respond")
    async def respond_cobuyer_room(room_id: str, request: Request) -> Dict[str, Any]:
        cleaned_id = validate_room_id(room_id)
        room = store.get_room(cleaned_id)
        if room is None:
            raise ApiDomainError(404, "NOT_FOUND", "Co-buyer room not found or expired.")
        payload = await _read_json_object(request)
        updated, _ = apply_room_response(room, payload)
        # Preserve original expiration timestamp
        exp_epoch = int(dt.datetime.fromisoformat(updated["expires_at"]).timestamp())
        store.save_room(updated, expires_epoch=exp_epoch)
        await broker.publish(cleaned_id, updated)
        return updated

    @router.get("/co-buyer/room/{room_id}/stream")
    async def stream_cobuyer_room(room_id: str, request: Request) -> StreamingResponse:
        cleaned_id = validate_room_id(room_id)
        initial_room = store.get_room(cleaned_id)
        if initial_room is None:
            raise ApiDomainError(404, "NOT_FOUND", "Co-buyer room not found or expired.")

        queue = broker.subscribe(cleaned_id)

        async def event_generator() -> AsyncGenerator[str, None]:
            try:
                yield f"event: room_state\ndata: {json.dumps(initial_room)}\n\n"
                while True:
                    if await request.is_disconnected():
                        break
                    try:
                        updated = await asyncio.wait_for(queue.get(), timeout=15.0)
                        yield f"event: room_updated\ndata: {json.dumps(updated)}\n\n"
                    except asyncio.TimeoutError:
                        yield f"event: ping\ndata: {{\"ts\": \"{dt.datetime.now(dt.timezone.utc).isoformat()}\"}}\n\n"
            finally:
                broker.unsubscribe(cleaned_id, queue)

        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
            },
        )

    @router.post("/cooling-off")
    async def cooling_off(request: Request) -> Dict[str, Any]:
        payload = await _read_json_object(request)
        return handle_cooling_off(payload, allow_aws_scheduler=False)

    @router.get("/index")
    async def fairness_index(include_empirical: bool = Query(default=True)) -> Dict[str, Any]:
        records = store.list_all_audits()
        return handle_get_index(records, include_empirical=include_empirical)

    @router.get("/tts/hindi")
    async def tts_hindi_get(
        text: Optional[str] = Query(default=None, max_length=500),
        clip: Optional[str] = Query(default=None),
    ) -> Response:
        try:
            req = TtsRequest(text=text, clip=clip)  # type: ignore[arg-type]
        except ValidationError as exc:
            raise ApiDomainError(
                422,
                "VALIDATION_ERROR",
                "Invalid TTS query parameters.",
                details=format_pydantic_details(exc),
            ) from exc
        enforce_zero_pii({"text": req.text or ""})
        spoken_text = (req.text or "").strip() or TTS_PRESETS.get(
            req.clip or "trap_summary",
            TTS_PRESETS["trap_summary"],
        )
        mp3_bytes = await _synthesize_hindi_mp3(spoken_text, resolved_tts)
        return Response(
            content=mp3_bytes,
            media_type="audio/mpeg",
            headers={"Cache-Control": "public, max-age=86400"},
        )

    @router.post("/tts/hindi")
    async def tts_hindi_post(request: Request) -> Response:
        payload = await _read_json_object(request)
        enforce_zero_pii(payload)
        try:
            req = TtsRequest(**payload)
        except ValidationError as exc:
            raise ApiDomainError(
                422,
                "VALIDATION_ERROR",
                "Invalid TTS request payload.",
                details=format_pydantic_details(exc),
            ) from exc
        spoken_text = (req.text or "").strip() or TTS_PRESETS.get(
            req.clip or "trap_summary",
            TTS_PRESETS["trap_summary"],
        )
        mp3_bytes = await _synthesize_hindi_mp3(spoken_text, resolved_tts)
        return Response(
            content=mp3_bytes,
            media_type="audio/mpeg",
            headers={"Cache-Control": "public, max-age=86400"},
        )

    app.include_router(router)
    app.include_router(router, prefix="/api/v1", include_in_schema=False)
    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "local_server:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000")),
        reload=False,
    )
