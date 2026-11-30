"""Offline tests for the Polly TTS Lambda (a fake Polly client; no AWS calls)."""

from __future__ import annotations

import base64
import io
import json

import pytest

from backend.lambdas import tts_handler


class FakePolly:
    def __init__(self, audio: bytes = b"ID3FAKEMP3", fail: bool = False) -> None:
        self.audio = audio
        self.fail = fail
        self.calls: list[dict[str, object]] = []

    def synthesize_speech(self, **kwargs: object) -> dict[str, io.BytesIO]:
        self.calls.append(kwargs)
        if self.fail:
            raise RuntimeError("Polly unavailable")
        return {"AudioStream": io.BytesIO(self.audio)}


def _event(body: dict[str, object], path: str = "/tts/hindi", method: str = "POST") -> dict[str, object]:
    return {
        "version": "2.0",
        "rawPath": path,
        "requestContext": {"requestId": "t1", "http": {"method": method, "path": path}},
        "headers": {"content-type": "application/json"},
        "body": json.dumps(body),
        "isBase64Encoded": False,
    }


def test_polly_called_with_hindi_neural_kajal(monkeypatch: pytest.MonkeyPatch) -> None:
    fake = FakePolly()
    monkeypatch.setattr(tts_handler, "get_aws_client", lambda *_a, **_k: fake)
    res = tts_handler.lambda_handler(_event({"text": "आपकी असली ब्याज दर सत्रह दशमलव पाँच नौ प्रतिशत है।"}))
    assert res["statusCode"] == 200
    assert res["isBase64Encoded"] is True
    assert res["headers"]["Content-Type"] == "audio/mpeg"
    assert base64.b64decode(res["body"]) == b"ID3FAKEMP3"
    call = fake.calls[0]
    assert call["VoiceId"] == "Kajal" and call["LanguageCode"] == "hi-IN" and call["Engine"] == "neural"
    assert call["OutputFormat"] == "mp3"


def test_preset_clip_used_when_no_text(monkeypatch: pytest.MonkeyPatch) -> None:
    fake = FakePolly()
    monkeypatch.setattr(tts_handler, "get_aws_client", lambda *_a, **_k: fake)
    assert tts_handler.lambda_handler(_event({"clip": "cooling_off"}))["statusCode"] == 200
    assert fake.calls[0]["Text"] == tts_handler.TTS_PRESETS["cooling_off"]


def test_polly_failure_returns_502_so_the_web_app_can_fall_back(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(tts_handler, "get_aws_client", lambda *_a, **_k: FakePolly(fail=True))
    res = tts_handler.lambda_handler(_event({"text": "नमस्ते"}))
    assert res["statusCode"] == 502
    assert json.loads(res["body"])["error"]["code"] == "TTS_UNAVAILABLE"


def test_pii_and_oversize_text_never_reach_polly(monkeypatch: pytest.MonkeyPatch) -> None:
    fake = FakePolly()
    monkeypatch.setattr(tts_handler, "get_aws_client", lambda *_a, **_k: fake)
    pan = tts_handler.lambda_handler(_event({"text": "मेरा PAN ABCDE1234F है"}))
    assert pan["statusCode"] == 400 and json.loads(pan["body"])["error"]["code"] == "PII_DETECTED"
    long = tts_handler.lambda_handler(_event({"text": "क" * 501}))
    assert long["statusCode"] == 422
    wrong_route = tts_handler.lambda_handler(_event({"text": "x"}, path="/tts/english"))
    assert wrong_route["statusCode"] == 404
    assert fake.calls == []
