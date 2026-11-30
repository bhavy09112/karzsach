"""AWS Lambda handler for POST /tts/hindi: speaks the verdict in Hindi with Amazon Polly.

Contract (mirrors the local FastAPI server): body {"text": "...up to 500 chars"} or
{"clip": "trap_summary|prepayment_illegal|dla_unlisted|cooling_off"}; returns audio/mpeg.
Polly neural `Kajal` (hi-IN) is used. On any Polly failure the API returns 502 TTS_UNAVAILABLE and
the web app falls back to the device's own Hindi voice, so a TTS outage never blocks the audit.
No text is stored; the zero-PII guard runs on the text before it is sent to Polly.
"""

from __future__ import annotations

import base64
from typing import Any, Dict, Optional

from pydantic import ValidationError

from lambdas.common import (
    SECURITY_HEADERS,
    ApiDomainError,
    build_error_response,
    enforce_zero_pii,
    get_aws_client,
    get_http_method_and_path,
    logger,
    new_request_id,
    parse_json_body,
)
from lambdas.schemas import TtsRequest, format_pydantic_details

POLLY_VOICE_ID = "Kajal"
POLLY_LANGUAGE = "hi-IN"
POLLY_ENGINE = "neural"

TTS_PRESETS: Dict[str, str] = {
    "trap_summary": "सावधान! शून्य प्रतिशत नो कॉस्ट ईएमआई में छुपा शुल्क और जीएसटी जोड़कर असली वार्षिक ब्याज पच्चीस प्रतिशत से ज्यादा हो सकता है।",
    "prepayment_illegal": "आरबीआई के जनवरी दो हजार छब्बीस नियम के अनुसार फ्लोटिंग ब्याज ऋण पर फोरक्लोजर शुल्क अवैध हो सकता है।",
    "dla_unlisted": "चेतावनी! यह लोन ऐप सत्यापित आरबीआई सूची में नहीं मिला। केवाईसी साझा करने से पहले आधिकारिक वेबसाइट पर जांच करें।",
    "cooling_off": "आरबीआई डिजिटल लेंडिंग नियमों के तहत आप कूलिंग ऑफ अवधि में बिना जुर्माने के ऋण से बाहर निकल सकते हैं।",
}


def resolve_spoken_text(payload: Dict[str, Any]) -> str:
    """Validate the request body and return the text to speak (custom text or a preset clip)."""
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
    return (req.text or "").strip() or TTS_PRESETS[req.clip or "trap_summary"]


def synthesize_hindi_mp3(text: str, polly_client: Optional[Any] = None) -> bytes:
    """Call Amazon Polly (neural, hi-IN) and return MP3 bytes. Raises ApiDomainError(502) on failure."""
    client = polly_client if polly_client is not None else get_aws_client("polly")
    if client is None:
        raise ApiDomainError(502, "TTS_UNAVAILABLE", "Text-to-speech is unavailable right now.")
    try:
        response = client.synthesize_speech(
            Text=text,
            OutputFormat="mp3",
            VoiceId=POLLY_VOICE_ID,
            LanguageCode=POLLY_LANGUAGE,
            Engine=POLLY_ENGINE,
        )
        audio = response["AudioStream"].read()
    except Exception as exc:
        logger.warning("Polly synthesis failed (%s)", type(exc).__name__)
        raise ApiDomainError(502, "TTS_UNAVAILABLE", "Text-to-speech is unavailable right now.") from exc
    if not audio:
        raise ApiDomainError(502, "TTS_UNAVAILABLE", "Text-to-speech returned no audio.")
    return audio


def build_audio_response(mp3_bytes: bytes) -> Dict[str, Any]:
    """API Gateway HTTP API v2 binary response (base64-encoded audio/mpeg)."""
    headers = dict(SECURITY_HEADERS)
    headers["Content-Type"] = "audio/mpeg"
    headers["Cache-Control"] = "public, max-age=86400"
    return {
        "statusCode": 200,
        "headers": headers,
        "isBase64Encoded": True,
        "body": base64.b64encode(mp3_bytes).decode("ascii"),
    }


def lambda_handler(event: Dict[str, Any], _context: Any = None) -> Dict[str, Any]:
    """AWS Lambda entrypoint for POST /tts/hindi."""
    request_id = new_request_id(event)
    try:
        method, path = get_http_method_and_path(event)
        if method != "POST" or not path.endswith("/tts/hindi"):
            return build_error_response(404, "NOT_FOUND", "Route not found.", request_id)
        payload = parse_json_body(event)
        text = resolve_spoken_text(payload)
        return build_audio_response(synthesize_hindi_mp3(text))
    except ApiDomainError as exc:
        return build_error_response(exc.status_code, exc.code, exc.message, request_id, exc.details)
    except Exception as exc:  # pragma: no cover
        logger.exception("Unhandled error in tts_handler [%s]: %s", request_id, type(exc).__name__)
        return build_error_response(
            500,
            "INTERNAL_ERROR",
            "Text-to-speech failed. Quote request_id for diagnostics.",
            request_id,
        )
