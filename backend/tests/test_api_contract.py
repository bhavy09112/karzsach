"""End-to-end API contract tests against the real FastAPI app (isolated temp store).

These pin the guarantees the demo and the judges depend on: contract shapes, exact
money math, zero-PII rejection, k-anonymity (n >= 5), demo-run exclusion from the
public index, the live co-buyer loop, and honest DLA wording.
"""

from __future__ import annotations

import math
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.local_server import create_app

NCE_PAYLOAD: dict[str, object] = {
    "audit_mode": "no_cost_emi",
    "lender_name": "HDFC Bank",
    "lender_tier": "major_commercial_bank",
    "borrower_purpose": "individual_non_business",
    "rate_type": "fixed",
    "principal_or_cash_price": 79900,
    "instant_discount_lost": 4000,
    "processing_fee": 299,
    "fee_gst_pct": 18,
    "tenure_months": 9,
    "emi_amount": round(79900 / 9, 2),
    "advertised_rate_pct": 0,
    "advertised_rate_basis": "no_cost_emi",
    "emi_interest_gst_pct": 18,
    "bank_subvention_interest_rate_pct": 15,
    "demo_flag": True,
    "store_anonymized": False,
    "category": "ecommerce_nce",
}


@pytest.fixture()
def client(tmp_path: Path) -> Iterator[TestClient]:
    app = create_app(
        db_path=tmp_path / "t.db",
        upload_dir=tmp_path / "uploads",
        tts_cache_dir=tmp_path / "tts",
        rate_limit_per_min=100000,
    )
    with TestClient(app) as test_client:
        yield test_client


def test_health_contract(client: TestClient) -> None:
    body = client.get("/health").json()
    assert body["status"] == "ok"
    assert body["region"] == "ap-southeast-2"
    assert body["version"] == "2.0.0"


def test_audit_kfs_contract_shape_and_exact_math(client: TestClient) -> None:
    res = client.post("/audit-kfs", json=NCE_PAYLOAD)
    assert res.status_code == 200
    body = res.json()
    for key in (
        "audit_id",
        "verdict_level",
        "headline_en",
        "headline_hi",
        "math",
        "rbi_compliance",
        "dla_check",
        "voice_script_hi",
        "dispute_kit",
        "disclaimer_en",
        "disclaimer_hi",
    ):
        assert key in body, f"missing contract key: {key}"
    assert body["verdict_level"] in {"HIGH_TRAP", "CAUTION", "FAIR_DISCLOSED"}

    math_block = body["math"]
    # Independent derivation (see test_xirr_apr): effective APR 17.59%, interest 4,773.18.
    assert math.isclose(math_block["true_effective_apr_pct"], 17.59, abs_tol=0.02)
    assert math.isclose(math_block["cost_breakdown"]["emi_interest_component"], 4773.18, abs_tol=0.02)
    assert math.isclose(math_block["cost_breakdown"]["processing_fee_incl_gst"], 352.82, abs_tol=0.01)
    breakdown = math_block["cost_breakdown"]
    # Money must reconcile: the displayed lines sum to the headline hidden cost. The embedded
    # interest of a merchant-subvented No-Cost EMI is informational and must NOT be added.
    itemised = (
        breakdown["foregone_instant_discount"]
        + breakdown["processing_fee_incl_gst"]
        + breakdown["emi_excess_over_price"]
        + breakdown["gst_on_emi_interest"]
        + breakdown["bundled_insurance"]
        + breakdown["upfront_other_charges"]
    )
    assert math.isclose(math_block["hidden_rupee_cost"], itemised, abs_tol=1.0)
    assert math.isclose(math_block["hidden_rupee_cost"], 5212.01, abs_tol=0.05)
    assert any("ऀ" <= ch <= "ॿ" for ch in body["headline_hi"])


def test_borrower_paid_interest_reconciles_too(client: TestClient) -> None:
    """When EMIs exceed the listed price the extra interest is additive and still reconciles."""
    payload = dict(
        NCE_PAYLOAD,
        audit_mode="personal_loan",
        emi_amount=9441.83,  # 15% p.a. reducing on 79,900 over 9 months
        advertised_rate_pct=15,
        advertised_rate_basis="reducing_annual",
        bank_subvention_interest_rate_pct=None,
        instant_discount_lost=0,
        processing_fee=0,
    )
    math_block = client.post("/audit-kfs", json=payload).json()["math"]
    breakdown = math_block["cost_breakdown"]
    assert math.isclose(breakdown["emi_excess_over_price"], 9441.83 * 9 - 79900, abs_tol=0.05)
    itemised = (
        breakdown["foregone_instant_discount"]
        + breakdown["processing_fee_incl_gst"]
        + breakdown["emi_excess_over_price"]
        + breakdown["gst_on_emi_interest"]
        + breakdown["bundled_insurance"]
        + breakdown["upfront_other_charges"]
    )
    assert math.isclose(math_block["hidden_rupee_cost"], itemised, abs_tol=1.0)
    # Independent bisection IRR with 18% GST on each month's interest: 19.21% effective,
    # versus 16.08% for the plain 15% nominal rate. The GST on interest is the hidden part.
    assert math.isclose(math_block["true_effective_apr_pct"], 19.21, abs_tol=0.02)


def test_fixed_rate_loan_is_never_called_illegal_to_charge(client: TestClient) -> None:
    """RBI/2025-26/64 bans foreclosure fees on FLOATING-rate loans only; never overclaim."""
    payload = dict(NCE_PAYLOAD, rate_type="fixed", sanction_or_renewal_date="2026-03-01")
    verdict = client.post("/audit-kfs", json=payload).json()["rbi_compliance"]["prepayment_verdict"]
    assert verdict["status"] != "ILLEGAL_TO_CHARGE"
    assert "RBI/2025-26/64" in verdict["rule_cite"]


def test_validation_errors_use_the_documented_envelope(client: TestClient) -> None:
    res = client.post("/audit-kfs", json={"audit_mode": "no_cost_emi", "tenure_months": 0})
    assert res.status_code == 422
    err = res.json()["error"]
    assert err["code"] == "VALIDATION_ERROR"
    assert err["request_id"]
    assert isinstance(err["details"], list) and err["details"]


def test_unknown_fields_are_never_echoed_or_stored(client: TestClient) -> None:
    """Unknown fields are ignored (not stored, not echoed); PII-shaped values are rejected."""
    res = client.post(
        "/audit-kfs",
        json=dict(NCE_PAYLOAD, borrower_name="Ravi Kumar", store_anonymized=True, demo_flag=False),
    )
    assert res.status_code == 200
    assert "Ravi Kumar" not in res.text

    stored = client.app.state.store.list_all_audits()  # type: ignore[attr-defined]
    assert stored and "Ravi Kumar" not in repr(stored)

    leaked = client.post("/audit-kfs", json=dict(NCE_PAYLOAD, notes="PAN is ABCDE1234F"))
    assert leaked.status_code == 400
    assert leaked.json()["error"]["code"] == "PII_DETECTED"


def test_unmasked_pan_and_aadhaar_are_rejected_not_stored(client: TestClient) -> None:
    room = client.post(
        "/co-buyer/room",
        json={"audit_id": "ks-abc123", "sender_label": "ABCDE1234F", "summary": {}},
    )
    assert room.status_code == 400
    assert room.json()["error"]["code"] == "PII_DETECTED"

    aadhaar = client.post(
        "/co-buyer/room",
        json={"audit_id": "ks-abc123", "sender_label": "Ravi", "summary": {"note": "2345 6789 0123"}},
    )
    assert aadhaar.status_code == 400
    assert aadhaar.json()["error"]["code"] == "PII_DETECTED"


def test_cobuyer_round_trip_updates_room(client: TestClient) -> None:
    created = client.post(
        "/co-buyer/room",
        json={"audit_id": "ks-abc123", "sender_label": "Ravi", "summary": {"true_apr": 17.59}},
    )
    assert created.status_code == 201
    room = created.json()
    room_id = room["room_id"]
    assert room["status"] == "WAITING_SECOND_OPINION"
    assert room["share_path"] == f"/room/{room_id}"

    replied = client.post(
        f"/co-buyer/room/{room_id}/respond",
        json={"decision": "PAUSE_WAIT", "note": "Wait, compare with cash price", "responder_label": "Papa"},
    )
    assert replied.status_code == 200
    assert replied.json()["latest_decision"] == "PAUSE_WAIT"

    fetched = client.get(f"/co-buyer/room/{room_id}").json()
    assert fetched["latest_decision"] == "PAUSE_WAIT"
    assert len(fetched["responses"]) == 1


def test_cobuyer_rejects_bad_decision_and_unknown_room(client: TestClient) -> None:
    room_id = client.post(
        "/co-buyer/room",
        json={"audit_id": "ks-abc123", "sender_label": "Ravi", "summary": {}},
    ).json()["room_id"]
    bad = client.post(f"/co-buyer/room/{room_id}/respond", json={"decision": "YOLO"})
    assert bad.status_code == 422
    assert client.get("/co-buyer/room/ZZZZZZ").status_code in (404, 422)


def test_dla_search_is_honest_about_absence(client: TestClient) -> None:
    hit = client.get("/dla/search", params={"q": "kreditbee"}).json()
    assert hit["total_matches"] >= 1
    assert hit["rbi_direct_check_url"].startswith("https://www.rbi.org.in")

    miss = client.get("/dla/search", params={"q": "totally-unknown-lender-xyz"}).json()
    assert miss["total_matches"] == 0
    assert "NOT proof of illegality" in miss["registry_note"]
    assert miss["rbi_direct_check_url"]


def test_cooling_off_returns_ics_and_deadline(client: TestClient) -> None:
    res = client.post(
        "/cooling-off",
        json={
            "audit_id": "ks-abc123",
            "lender_name": "HDFC Bank",
            "disbursed_at": "2026-11-29",
            "cooling_off_days": 3,
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["deadline_iso"].startswith("2026-12-02")
    assert body["ics_content"].startswith("BEGIN:VCALENDAR")
    assert body["ses_scheduled"] is False


def test_index_excludes_demo_runs_and_suppresses_small_cells(client: TestClient) -> None:
    # Demo runs must never reach the public index.
    for _ in range(6):
        client.post("/audit-kfs", json=dict(NCE_PAYLOAD, demo_flag=True, store_anonymized=True))
    body = client.get("/index").json()
    assert body["total_real_audits"] == 0
    assert body["excluded_demo_audits"] >= 1 or body["cells"] == []

    # 4 real audits: still suppressed (k-anonymity n >= 5).
    for _ in range(4):
        client.post("/audit-kfs", json=dict(NCE_PAYLOAD, demo_flag=False, store_anonymized=True))
    cells = client.get("/index").json()["cells"]
    assert all(cell["suppressed"] for cell in cells)

    # 5th real audit unlocks the cell.
    client.post("/audit-kfs", json=dict(NCE_PAYLOAD, demo_flag=False, store_anonymized=True))
    unlocked = [c for c in client.get("/index").json()["cells"] if not c["suppressed"]]
    assert unlocked and unlocked[0]["sample_count"] >= 5


def test_security_headers_and_request_id_present(client: TestClient) -> None:
    res = client.get("/health")
    assert res.headers.get("x-request-id")
    assert res.headers.get("x-content-type-options") == "nosniff"
