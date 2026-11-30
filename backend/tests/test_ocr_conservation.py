"""Unit tests for OCR conservation, DLA lookup, and fairness k-anonymity."""

from __future__ import annotations

from backend.forensics.dla_lookup import (
    RBI_DLA_DIRECT_URL,
    check_lender_dla,
    load_dla_registry,
    search_dla_entries,
)
from backend.forensics.fairness_index import aggregate_fairness_index
from backend.forensics.models import FairnessAuditRecord, OcrFieldOverrides
from backend.forensics.ocr_conservation import audit_screenshot_text


def test_ocr_clean_nce_checkout_conservation_ok() -> None:
    ocr_text = (
        "HDFC Bank No Cost EMI\n"
        "Price: ₹69,999\n"
        "Instant Discount Lost: ₹3,000\n"
        "EMI: ₹8,112 x 9 months\n"
        "Processing Fee: ₹299 + 18% GST"
    )
    res = audit_screenshot_text(ocr_text)
    assert res.ocr_status == "CONSERVATION_OK"
    assert res.conservation_passed is True
    assert res.extracted.cash_price == 69999.0
    assert res.extracted.instant_discount_lost == 3000.0
    assert res.extracted.emi_amount == 8112.0
    assert res.extracted.tenure_months == 9
    assert res.extracted.processing_fee == 299.0
    assert res.extracted.fee_gst_pct == 18.0
    assert "HDFC" in res.extracted.lender_name
    assert res.audit is not None
    assert res.audit.verdict_level == "HIGH_TRAP"


def test_ocr_bajaj_messy_format_inr_rs_conservation_ok() -> None:
    ocr_text = (
        "Bajaj Finserv EMI Card\n"
        "Order Total Rs. 79,900\n"
        "Instant Bank Discount INR 4,000\n"
        "9 EMIs of Rs 9,200\n"
        "PF Rs. 499 + 18% GST\n"
        "0% Interest"
    )
    res = audit_screenshot_text(ocr_text)
    assert res.ocr_status == "CONSERVATION_OK"
    assert res.extracted.cash_price == 79900.0
    assert res.extracted.instant_discount_lost == 4000.0
    assert res.extracted.emi_amount == 9200.0
    assert res.extracted.tenure_months == 9
    assert res.extracted.processing_fee == 499.0
    assert res.extracted.lender_name == "Bajaj Finserv"
    assert res.audit is not None


def test_ocr_flat_rate_pm_extraction() -> None:
    ocr_text = (
        "KreditBee Personal Loan\n"
        "Loan Amount: ₹1,00,000\n"
        "Interest: 1.5% p.m. flat\n"
        "Tenure: 12 months\n"
        "EMI: ₹9,833\n"
        "Processing Fee: ₹2,500"
    )
    res = audit_screenshot_text(ocr_text)
    assert res.ocr_status == "CONSERVATION_OK"
    assert res.extracted.cash_price == 100000.0
    assert res.extracted.advertised_rate_pct == 1.5
    assert res.extracted.advertised_rate_basis == "flat_monthly"
    assert res.audit is not None
    assert res.audit.math.true_effective_apr_pct > 30.0


def test_ocr_fails_conservation_dropped_emi_digit() -> None:
    # Rekognition dropped a digit: 812 instead of 8112 -> 812 * 9 = 7,308 < 69,999
    ocr_text = (
        "Price: ₹69,999\n"
        "EMI: ₹812 x 9 months\n"
        "Processing Fee: ₹299"
    )
    res = audit_screenshot_text(ocr_text)
    assert res.ocr_status == "NEEDS_CONFIRM"
    assert res.conservation_passed is False
    assert "emi_amount" in res.suspicious_fields
    assert res.audit is None


def test_ocr_fails_conservation_apr_above_250pct() -> None:
    ocr_text = (
        "Price: ₹10,000\n"
        "EMI: ₹9,000 x 6 months\n"
        "Processing Fee: ₹0"
    )
    res = audit_screenshot_text(ocr_text)
    assert res.ocr_status == "NEEDS_CONFIRM"
    assert res.conservation_passed is False
    assert res.implied_apr_pct is not None and res.implied_apr_pct > 250.0
    assert res.audit is None


def test_ocr_fails_when_missing_required_fields() -> None:
    res = audit_screenshot_text("No Cost EMI available on HDFC Credit Card today")
    assert res.ocr_status == "NEEDS_CONFIRM"
    assert res.conservation_passed is False
    assert set(res.suspicious_fields) == {"cash_price", "emi_amount", "tenure_months"}
    assert res.audit is None


def test_ocr_overrides_repair_corrupted_scan() -> None:
    corrupted = "HDFC Bank\nPrice: ₹69,999\nEMI: ₹812 x 9 months\nProcessing Fee: ₹299"
    failed = audit_screenshot_text(corrupted)
    assert failed.ocr_status == "NEEDS_CONFIRM"

    repaired = audit_screenshot_text(
        corrupted,
        overrides=OcrFieldOverrides(emi_amount=8112.0, instant_discount_lost=3000.0),
    )
    assert repaired.ocr_status == "CONSERVATION_OK"
    assert repaired.conservation_passed is True
    assert repaired.audit is not None


def test_dla_lookup_exact_and_fuzzy_verified() -> None:
    entries = load_dla_registry()
    assert len(entries) >= 35
    for entry in entries:
        assert entry.verified_on == "2026-11-29"
        assert entry.source

    for query in ("HDFC Bank", "Bajaj Finserv", "KreditBee", "Moneyview", "Navi", "Fibe", "PaySense"):
        res = check_lender_dla(query)
        assert res.status == "VERIFIED_IN_CURATED_RBI_LIST"
        assert res.matched_app is not None
        assert res.matched_app.gro_email
        assert res.rbi_direct_check_url == RBI_DLA_DIRECT_URL


def test_dla_lookup_unlisted_app_never_guessed() -> None:
    for unknown_name in ("InstantRupeeCash99", "QuickLoanBabaApp", ""):
        res = check_lender_dla(unknown_name)
        assert res.status == "NOT_FOUND_IN_CURATED_TOP150"
        assert res.matched_app is None
        assert res.rbi_direct_check_url == RBI_DLA_DIRECT_URL
        assert res.warning_en


def test_dla_search_returns_ranked_results() -> None:
    results = search_dla_entries("bajaj")
    assert len(results) >= 1
    assert results[0].app_name == "Bajaj Finserv"
    all_slice = search_dla_entries("", limit=5)
    assert len(all_slice) == 5


def _sample_record(*, demo_flag: bool = False, apr: float = 28.0) -> FairnessAuditRecord:
    return FairnessAuditRecord(
        category="ecommerce_nce",
        lender_tier="nbfc_ml",
        advertised_rate_pct=0.0,
        true_effective_apr_pct=apr,
        apr_gap_pct=apr,
        hidden_rupee_cost=4500.0,
        has_kfs_violation=True,
        demo_flag=demo_flag,
    )


def test_fairness_index_suppresses_cells_below_5() -> None:
    records = [_sample_record(demo_flag=False) for _ in range(4)]
    summary = aggregate_fairness_index(records)
    assert summary.total_real_audits == 4
    assert summary.suppressed_cells_count == 1
    cell = summary.cells[0]
    assert cell.sample_count == 4
    assert cell.suppressed is True
    assert cell.avg_true_apr_pct is None
    assert cell.median_hidden_cost_rupees is None


def test_fairness_index_publishes_cell_at_exact_5_records() -> None:
    records = [
        _sample_record(demo_flag=False, apr=20.0 + i * 2.0) for i in range(5)
    ]
    summary = aggregate_fairness_index(records)
    assert summary.total_real_audits == 5
    assert summary.suppressed_cells_count == 0
    cell = summary.cells[0]
    assert cell.suppressed is False
    assert cell.avg_true_apr_pct == 24.0
    assert cell.median_hidden_cost_rupees == 4500.0
    assert cell.kfs_violation_rate_pct == 100.0


def test_fairness_index_excludes_demo_flag_true() -> None:
    records = [_sample_record(demo_flag=True) for _ in range(6)] + [
        _sample_record(demo_flag=False) for _ in range(3)
    ]
    summary = aggregate_fairness_index(records)
    assert summary.excluded_demo_audits == 6
    assert summary.total_real_audits == 3
    assert summary.suppressed_cells_count == 1
    assert summary.cells[0].suppressed is True


def test_empirical_offers_json_has_zero_fabricated_user_audits() -> None:
    summary = aggregate_fairness_index()
    assert summary.total_real_audits == 0
    assert summary.verified_public_examples_count >= 5
