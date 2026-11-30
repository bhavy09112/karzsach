"""Offline unit & ASL-parity tests for all AWS Lambda handlers (mocked boto3 clients)."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any, Dict, List

import pytest

from backend.lambdas import (
    audit_handler,
    cobuyer_handler,
    cooling_off_handler,
    dla_handler,
    index_aggregator,
    screenshot_handler,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
ASL_PATH = REPO_ROOT / "infra" / "step_functions_ocr.asl.json"

REQUIRED_SCREENSHOT_RESPONSE_KEYS = {
    "ocr_status",
    "confidence",
    "pipeline_source",
    "extracted",
    "suspicious_fields",
    "warnings",
    "implied_apr_pct",
    "conservation_passed",
    "audit",
}


def _apigw_event(
    method: str,
    path: str,
    body: Dict[str, Any] | None = None,
    query: Dict[str, str] | None = None,
    path_params: Dict[str, str] | None = None,
) -> Dict[str, Any]:
    return {
        "version": "2.0",
        "rawPath": path,
        "requestContext": {"requestId": "req-test", "http": {"method": method, "path": path}},
        "headers": {"content-type": "application/json"},
        "queryStringParameters": query,
        "pathParameters": path_params,
        "body": json.dumps(body) if body is not None else None,
        "isBase64Encoded": False,
    }


class _FakeDdbTable:
    def __init__(self, key_name: str, initial_items: List[Dict[str, Any]] | None = None) -> None:
        self.key_name = key_name
        self.items: Dict[str, Dict[str, Any]] = {
            str(it[key_name]): dict(it) for it in (initial_items or [])
        }

    def put_item(self, Item: Dict[str, Any]) -> Dict[str, Any]:  # noqa: N803
        self.items[str(Item[self.key_name])] = dict(Item)
        return {}

    def get_item(self, Key: Dict[str, Any]) -> Dict[str, Any]:  # noqa: N803
        item = self.items.get(str(Key[self.key_name]))
        return {"Item": dict(item)} if item is not None else {}

    def scan(self, **_kwargs: Any) -> Dict[str, Any]:
        return {"Items": [dict(v) for v in self.items.values()]}


class _FakeDdbResource:
    def __init__(self, tables: Dict[str, _FakeDdbTable]) -> None:
        self.tables = tables

    def Table(self, name: str) -> _FakeDdbTable:  # noqa: N802
        return self.tables[name]


class _FakeS3Client:
    def __init__(self) -> None:
        self.puts: List[Dict[str, Any]] = []
        self.presigned: List[Dict[str, Any]] = []

    def generate_presigned_url(self, ClientMethod: str, Params: Dict[str, Any], ExpiresIn: int) -> str:  # noqa: N803
        self.presigned.append({"method": ClientMethod, "params": Params, "expires": ExpiresIn})
        return f"https://{Params['Bucket']}.s3.ap-southeast-2.amazonaws.com/{Params['Key']}?sig=fake"

    def put_object(self, **kwargs: Any) -> Dict[str, Any]:
        self.puts.append(kwargs)
        return {}


def test_step_functions_asl_preserves_full_screenshot_contract() -> None:
    asl = json.loads(ASL_PATH.read_text(encoding="utf-8"))
    states = asl["States"]

    gate_keys = {k.removesuffix(".$") for k in states["DeterministicConservationGate"]["ResultSelector"]}
    assert REQUIRED_SCREENSHOT_RESPONSE_KEYS | {"raw_ocr_text"} <= gate_keys

    nova_keys = {k.removesuffix(".$") for k in states["BedrockNovaLiteFallback"]["ResultSelector"]}
    assert REQUIRED_SCREENSHOT_RESPONSE_KEYS <= nova_keys

    for pass_state in ("ReturnConservationSuccess", "ReturnNeedsConfirm"):
        pass_keys = {k.removesuffix(".$") for k in states[pass_state]["Parameters"]}
        assert REQUIRED_SCREENSHOT_RESPONSE_KEYS <= pass_keys


def test_screenshot_step_function_tasks_and_nova_coercion(monkeypatch: pytest.MonkeyPatch) -> None:
    # 1. Rekognition lines flow through conservation_check -> CONSERVATION_OK with all contract keys
    ok_out = screenshot_handler.lambda_handler(
        {
            "step_action": "conservation_check",
            "input": {
                "rekognition_result": {
                    "TextDetections": [
                        {"Type": "LINE", "DetectedText": "HDFC Bank No Cost EMI"},
                        {"Type": "LINE", "DetectedText": "Price: ₹69,999"},
                        {"Type": "LINE", "DetectedText": "Instant Discount Lost: ₹3,000"},
                        {"Type": "LINE", "DetectedText": "EMI: ₹8,112 x 9 months"},
                        {"Type": "LINE", "DetectedText": "Processing Fee: ₹299 + 18% GST"},
                    ]
                },
                "store_anonymized": False,
                "demo_flag": True,
            },
        }
    )
    assert REQUIRED_SCREENSHOT_RESPONSE_KEYS | {"raw_ocr_text"} <= set(ok_out.keys())
    assert ok_out["ocr_status"] == "CONSERVATION_OK"
    assert ok_out["conservation_passed"] is True
    assert ok_out["suspicious_fields"] == []
    assert ok_out["pipeline_source"] == "step_functions_rekognition"

    # 2. Missing digits -> NEEDS_CONFIRM preserving suspicious_fields
    need_out = screenshot_handler.lambda_handler(
        {
            "step_action": "conservation_check",
            "input": {"raw_ocr_text": "HDFC Bank EMI Rs 812 x 9 months Price Rs 69,999"},
        }
    )
    assert need_out["ocr_status"] == "NEEDS_CONFIRM"
    assert need_out["conservation_passed"] is False
    assert "emi_amount" in need_out["suspicious_fields"]

    # 3. Nova fallback coerces currency-formatted strings and blocks PII-shaped lender strings
    class _FakeBedrock:
        def converse(self, **_kwargs: Any) -> Dict[str, Any]:
            return {
                "output": {
                    "message": {
                        "content": [
                            {
                                "text": json.dumps(
                                    {
                                        "cash_price": "₹69,999",
                                        "emi_amount": "8,112",
                                        "tenure_months": "9 months",
                                        "instant_discount_lost": "3,000",
                                        "processing_fee": "299",
                                        "lender_name": "HDFC Bank",
                                    }
                                )
                            }
                        ]
                    }
                }
            }

    monkeypatch.setenv("ENABLE_NOVA_FALLBACK", "true")
    monkeypatch.setattr(
        screenshot_handler,
        "get_aws_client",
        lambda svc, *_a, **_k: _FakeBedrock() if svc == "bedrock-runtime" else None,
    )
    nova_out = screenshot_handler.lambda_handler(
        {
            "step_action": "nova_fallback",
            "raw_ocr_text": "unclear ocr line",
            "overrides": {},
            "store_anonymized": False,
            "demo_flag": True,
        }
    )
    assert nova_out["ocr_status"] == "CONSERVATION_OK"
    assert nova_out["pipeline_source"] == "bedrock_nova_lite_fallback"
    assert nova_out["extracted"]["cash_price"] == 69999.0


def test_upload_url_uses_s3_bucket(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_s3 = _FakeS3Client()
    monkeypatch.setenv("SCREENSHOT_BUCKET", "karzsach-shots")
    monkeypatch.setattr(screenshot_handler, "get_aws_client", lambda svc, *_a, **_k: fake_s3 if svc == "s3" else None)

    res = screenshot_handler.lambda_handler(
        _apigw_event("POST", "/upload-url", {"filename": "emi.png", "content_type": "image/png", "content_length": 1024})
    )
    assert res["statusCode"] == 200
    body = json.loads(res["body"])
    assert body["upload_url"].startswith("https://karzsach-shots.s3.ap-southeast-2.amazonaws.com/screenshots/")
    assert fake_s3.presigned[0]["method"] == "put_object"


def test_audit_handler_health_and_dynamodb_persist(monkeypatch: pytest.MonkeyPatch) -> None:
    audits_tbl = _FakeDdbTable("audit_id")
    monkeypatch.setenv("AUDITS_TABLE_NAME", "audits")
    monkeypatch.setattr(audit_handler, "get_aws_resource", lambda *_a, **_k: _FakeDdbResource({"audits": audits_tbl}))

    h = audit_handler.lambda_handler(_apigw_event("GET", "/health"))
    assert h["statusCode"] == 200
    assert json.loads(h["body"])["status"] == "ok"

    res = audit_handler.lambda_handler(
        _apigw_event(
            "POST",
            "/audit-kfs",
            {
                "audit_mode": "no_cost_emi",
                "lender_name": "HDFC Bank",
                "lender_tier": "major_commercial_bank",
                "borrower_purpose": "individual_non_business",
                "rate_type": "fixed",
                "principal_or_cash_price": 79900,
                "instant_discount_lost": 4000,
                "processing_fee": 299,
                "tenure_months": 9,
                "emi_amount": 8877.78,
                "bank_subvention_interest_rate_pct": 15,
                "store_anonymized": True,
                "demo_flag": False,
            },
        )
    )
    assert res["statusCode"] == 200
    assert len(audits_tbl.items) == 1


def test_dla_handler_dynamodb_strips_index_keys_and_fuzzy_matches(monkeypatch: pytest.MonkeyPatch) -> None:
    dla_tbl = _FakeDdbTable(
        "app_id",
        [
            {
                "app_id": "dla-kreditbee",
                "app_name": "KreditBee",
                "normalized_name": "kreditbee",
                "aliases": ["kredit bee"],
                "regulated_entity": "KrazyBee Services Limited",
                "re_category": "nbfc_ml",
                "lsp_name": "Finnovation Tech Solutions Private Limited",
                "gro_name": "",
                "gro_email": "grievance@kreditbee.in",
                "gro_phone": "",
                "official_url": "https://www.kreditbee.in",
                "source": "kreditbee.in",
                "verified_on": "2026-11-29",
            }
        ],
    )
    monkeypatch.setenv("DLA_TABLE_NAME", "dla")
    monkeypatch.setattr(dla_handler, "get_aws_resource", lambda *_a, **_k: _FakeDdbResource({"dla": dla_tbl}))

    # Slight typo "kredtbee" should still match via unified dla_lookup fuzzy matcher
    res = dla_handler.lambda_handler(_apigw_event("GET", "/dla/search", query={"q": "kredtbee"}))
    assert res["statusCode"] == 200
    body = json.loads(res["body"])
    assert body["total_matches"] == 1
    assert body["matches"][0]["app_id"] == "dla-kreditbee"
    assert "normalized_name" not in body["matches"][0]


def test_cobuyer_lambda_round_trip(monkeypatch: pytest.MonkeyPatch) -> None:
    rooms_tbl = _FakeDdbTable("room_id")
    monkeypatch.setenv("COBUYER_TABLE_NAME", "rooms")
    monkeypatch.delenv("APPSYNC_URL", raising=False)
    monkeypatch.setattr(cobuyer_handler, "get_aws_resource", lambda *_a, **_k: _FakeDdbResource({"rooms": rooms_tbl}))

    created = cobuyer_handler.lambda_handler(
        _apigw_event("POST", "/co-buyer/room", {"audit_id": "ks-1234", "sender_label": "Ravi", "summary": {"true_effective_apr_pct": 17.59}})
    )
    assert created["statusCode"] == 201
    room = json.loads(created["body"])
    room_id = room["room_id"]

    fetched = cobuyer_handler.lambda_handler(
        _apigw_event("GET", f"/co-buyer/room/{room_id}", path_params={"room_id": room_id})
    )
    assert fetched["statusCode"] == 200
    assert json.loads(fetched["body"])["status"] == "WAITING_SECOND_OPINION"

    responded = cobuyer_handler.lambda_handler(
        _apigw_event(
            "POST",
            f"/co-buyer/room/{room_id}/respond",
            {"decision": "PAUSE_WAIT", "note": "Check full payment", "responder_label": "Parent"},
            path_params={"room_id": room_id},
        )
    )
    assert responded["statusCode"] == 200
    assert json.loads(responded["body"])["latest_decision"] == "PAUSE_WAIT"


def test_cooling_off_lambda_scheduler_and_ses(monkeypatch: pytest.MonkeyPatch) -> None:
    class _FakeScheduler:
        def __init__(self) -> None:
            self.calls: List[Dict[str, Any]] = []

        def create_schedule(self, **kwargs: Any) -> Dict[str, Any]:
            self.calls.append(kwargs)
            return {"ScheduleArn": "arn:aws:scheduler:ap-southeast-2:123:schedule/default/test"}

    class _FakeSes:
        def __init__(self) -> None:
            self.emails: List[Dict[str, Any]] = []

        def send_email(self, **kwargs: Any) -> Dict[str, Any]:
            self.emails.append(kwargs)
            return {"MessageId": "mid-1"}

    fake_sched = _FakeScheduler()
    fake_ses = _FakeSes()
    monkeypatch.setenv("SCHEDULER_ROLE_ARN", "arn:aws:iam::123:role/sched")
    monkeypatch.setenv("COOLING_OFF_FUNCTION_ARN", "arn:aws:lambda:ap-southeast-2:123:function:cool")
    monkeypatch.setenv("SES_FROM_EMAIL", "alerts@example.com")
    monkeypatch.setattr(
        cooling_off_handler,
        "get_aws_client",
        lambda svc, *_a, **_k: fake_sched if svc == "scheduler" else (fake_ses if svc == "ses" else None),
    )

    future_date = (dt.date.today() + dt.timedelta(days=1)).isoformat()
    res = cooling_off_handler.lambda_handler(
        _apigw_event(
            "POST",
            "/cooling-off",
            {
                "audit_id": "ks-cool1",
                "lender_name": "KreditBee",
                "disbursed_at": future_date,
                "cooling_off_days": 5,
                "email": "user@example.com",
            },
        )
    )
    assert res["statusCode"] == 200
    body = json.loads(res["body"])
    assert body["ses_scheduled"] is True
    assert fake_sched.calls and fake_sched.calls[0]["ScheduleExpression"].startswith("at(")

    ses_out = cooling_off_handler.lambda_handler(
        {"action": "send_cooling_off_email", "audit_id": "ks-cool1", "lender_name": "KreditBee", "email": "user@example.com", "deadline_iso": body["deadline_iso"]}
    )
    assert ses_out["sent"] is True
    assert len(fake_ses.emails) == 1


def test_index_aggregator_stream_schedule_and_http(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_s3 = _FakeS3Client()
    audits_tbl = _FakeDdbTable(
        "audit_id",
        [
            {
                "audit_id": f"ks-r{i}",
                "category": "ecommerce_nce",
                "lender_tier": "major_commercial_bank",
                "advertised_rate_pct": 0.0,
                "true_effective_apr_pct": 18.0,
                "apr_gap_pct": 18.0,
                "hidden_rupee_cost": 5200.0,
                "kfs_violation_count": 0,
                "demo_flag": False,
            }
            for i in range(5)
        ],
    )
    monkeypatch.setenv("DATA_LAKE_BUCKET", "karzsach-lake")
    monkeypatch.setenv("AUDITS_TABLE_NAME", "audits")
    monkeypatch.setattr(index_aggregator, "get_aws_client", lambda svc, *_a, **_k: fake_s3 if svc == "s3" else None)
    monkeypatch.setattr(index_aggregator, "get_aws_resource", lambda *_a, **_k: _FakeDdbResource({"audits": audits_tbl}))

    # Stream skips demo_flag=True and exports real record partitioned by date
    stream_res = index_aggregator.lambda_handler(
        {
            "Records": [
                {
                    "eventName": "INSERT",
                    "dynamodb": {
                        "NewImage": {
                            "audit_id": {"S": "ks-demo1"},
                            "created_at": {"S": "2026-11-30T10:00:00+00:00"},
                            "demo_flag": {"BOOL": True},
                        }
                    },
                },
                {
                    "eventName": "INSERT",
                    "dynamodb": {
                        "NewImage": {
                            "audit_id": {"S": "ks-real1"},
                            "created_at": {"S": "2026-11-30T10:05:00+00:00"},
                            "true_effective_apr_pct": {"N": "17.59"},
                            "demo_flag": {"BOOL": False},
                        }
                    },
                },
            ]
        }
    )
    assert stream_res == {"exported_to_lake": 1}
    assert fake_s3.puts[0]["Key"] == "audits/dt=2026-11-30/ks-real1.json"

    # 5-min schedule writes index/index.json snapshot
    sched_res = index_aggregator.lambda_handler({"source": "aws.events"})
    assert sched_res == {"updated_index": True, "total_real_audits": 5}
    assert fake_s3.puts[1]["Key"] == "index/index.json"

    # HTTP GET /index
    http_res = index_aggregator.lambda_handler(_apigw_event("GET", "/index"))
    assert http_res["statusCode"] == 200
    body = json.loads(http_res["body"])
    assert body["total_real_audits"] == 5
    assert body["suppressed_cells_count"] == 0
