"""Unit tests for RBI 2024-2026 regulatory compliance & dispute kit (backend/forensics/rbi_rules.py)."""

from __future__ import annotations

from datetime import date

from backend.forensics.audit import run_full_audit
from backend.forensics.models import KfsFlags, OfferAuditInput


def _base_loan(**overrides: object) -> OfferAuditInput:
    payload: dict[str, object] = {
        "audit_mode": "kfs_pdf",
        "lender_name": "HDFC Bank",
        "lender_tier": "major_commercial_bank",
        "borrower_purpose": "individual_non_business",
        "rate_type": "floating",
        "sanction_or_renewal_date": date(2026, 2, 15),
        "principal_or_cash_price": 200000.0,
        "processing_fee": 1000.0,
        "fee_gst_pct": 18.0,
        "tenure_months": 12,
        "emi_amount": 17583.0,
        "advertised_rate_pct": 10.0,
        "advertised_rate_basis": "reducing_annual",
        "emi_interest_gst_pct": 0.0,
        "foreclosure_fee_pct": 0.0,
        "lock_in_months": 0,
        "kfs_flags": KfsFlags(),
    }
    payload.update(overrides)
    return OfferAuditInput.model_validate(payload)


def test_floating_individual_non_business_post_jan2026_illegal_to_charge() -> None:
    offer = _base_loan(foreclosure_fee_pct=3.0)
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "ILLEGAL_TO_CHARGE"
    assert res.rbi_compliance.prepayment_verdict.foreclosure_fee_incl_gst == 0.0
    codes = {v.code for v in res.rbi_compliance.violations}
    assert "ILLEGAL_PREPAYMENT_PENALTY_FLOATING" in codes
    assert res.verdict_level == "HIGH_TRAP"


def test_floating_individual_lock_in_post_jan2026_illegal() -> None:
    offer = _base_loan(foreclosure_fee_pct=0.0, lock_in_months=6)
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "ILLEGAL_TO_CHARGE"
    codes = {v.code for v in res.rbi_compliance.violations}
    assert "ILLEGAL_PREPAYMENT_PENALTY_FLOATING" in codes


def test_fixed_rate_exempt_from_jan2026_ban_with_breakeven() -> None:
    offer = _base_loan(
        lender_name="KreditBee",
        lender_tier="nbfc_ml",
        rate_type="fixed",
        sanction_or_renewal_date=date(2026, 3, 1),
        principal_or_cash_price=100000.0,
        remaining_principal=100000.0,
        tenure_months=12,
        emi_amount=9263.45,  # ~20% p.a. reducing
        advertised_rate_pct=20.0,
        foreclosure_fee_pct=3.0,
        fee_gst_pct=18.0,
    )
    res = run_full_audit(offer)
    pv = res.rbi_compliance.prepayment_verdict
    assert pv.status == "ALLOWED_IF_DISCLOSED"
    assert pv.foreclosure_fee_incl_gst == 3540.0
    assert pv.net_prepayment_saving_rupees is not None and pv.net_prepayment_saving_rupees > 0.0
    assert pv.break_even_month is not None
    assert "EXEMPT" in pv.explanation_en
    codes = {v.code for v in res.rbi_compliance.violations}
    assert "ILLEGAL_PREPAYMENT_PENALTY_FLOATING" not in codes


def test_floating_pre_2026_date_returns_verify_loan_date() -> None:
    offer = _base_loan(sanction_or_renewal_date=date(2025, 11, 15))
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "VERIFY_LOAN_DATE"
    assert "2025-11-15" in res.rbi_compliance.prepayment_verdict.explanation_en


def test_floating_missing_date_returns_verify_loan_date() -> None:
    offer = _base_loan(sanction_or_renewal_date=None)
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "VERIFY_LOAN_DATE"


def test_mse_floating_tier1_major_bank_over_50l_illegal_to_charge() -> None:
    offer = _base_loan(
        borrower_purpose="mse",
        lender_tier="major_commercial_bank",
        principal_or_cash_price=7500000.0,
        sanctioned_limit=7500000.0,
        emi_amount=659369.0,
        foreclosure_fee_pct=2.0,
    )
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "ILLEGAL_TO_CHARGE"
    assert any(v.code == "ILLEGAL_PREPAYMENT_PENALTY_MSE" for v in res.rbi_compliance.violations)


def test_mse_floating_tier2_nbfc_ml_up_to_50l_illegal_to_charge() -> None:
    offer = _base_loan(
        lender_name="Lendingkart",
        borrower_purpose="mse",
        lender_tier="nbfc_ml",
        principal_or_cash_price=5000000.0,
        sanctioned_limit=5000000.0,
        emi_amount=439579.0,
        foreclosure_fee_pct=4.0,
    )
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "ILLEGAL_TO_CHARGE"
    assert any(v.code == "ILLEGAL_PREPAYMENT_PENALTY_MSE" for v in res.rbi_compliance.violations)


def test_mse_floating_tier2_sfb_over_50l_allowed_if_disclosed() -> None:
    offer = _base_loan(
        lender_name="slice",
        borrower_purpose="mse",
        lender_tier="sfb",
        principal_or_cash_price=6000000.0,
        sanctioned_limit=6000000.0,
        emi_amount=527495.0,
        foreclosure_fee_pct=2.5,
    )
    res = run_full_audit(offer)
    assert res.rbi_compliance.prepayment_verdict.status == "ALLOWED_IF_DISCLOSED"
    assert "₹50 lakh" in res.rbi_compliance.prepayment_verdict.explanation_en


def test_kfs_full_compliance_7_of_7() -> None:
    offer = _base_loan()
    res = run_full_audit(offer)
    assert res.rbi_compliance.kfs_score == "7/7"
    assert res.rbi_compliance.violations == []


def test_kfs_all_violations_and_unlisted_fee_detected() -> None:
    bad_flags = KfsFlags(
        apr_disclosed=False,
        amortization_schedule_present=False,
        cooling_off_days=0,
        kfs_validity_working_days=2,
        non_compounding_penal_charges=False,
        gro_contact_present=False,
        prepayment_clause_disclosed=False,
        unlisted_fee_claimed=True,
    )
    offer = _base_loan(kfs_flags=bad_flags)
    res = run_full_audit(offer)
    assert res.rbi_compliance.kfs_score == "0/7"
    codes = {v.code for v in res.rbi_compliance.violations}
    assert codes == {
        "KFS_APR_MISSING",
        "KFS_AMORTIZATION_MISSING",
        "KFS_COOLING_OFF_MISSING",
        "KFS_VALIDITY_SHORT",
        "KFS_PENAL_COMPOUNDING",
        "KFS_GRO_MISSING",
        "KFS_PREPAYMENT_UNDISCLOSED",
        "KFS_UNLISTED_FEE",
    }


def test_kfs_short_tenor_under_7d_allows_1_working_day_validity() -> None:
    flags = KfsFlags(loan_tenor_days=5, kfs_validity_working_days=1)
    offer = _base_loan(kfs_flags=flags)
    res = run_full_audit(offer)
    assert res.rbi_compliance.kfs_score == "7/7"
    assert not any(v.code == "KFS_VALIDITY_SHORT" for v in res.rbi_compliance.violations)


def test_kfs_credit_card_exemption() -> None:
    cc_flags = KfsFlags(
        apr_disclosed=False,
        amortization_schedule_present=False,
        is_credit_card_emi=True,
    )
    offer = _base_loan(kfs_flags=cc_flags, rate_type="fixed")
    res = run_full_audit(offer)
    assert res.rbi_compliance.kfs_score == "EXEMPT_CC_MITC"
    assert not any(v.code == "KFS_APR_MISSING" for v in res.rbi_compliance.violations)


def test_bilingual_hindi_english_and_dispute_kit_cms_url() -> None:
    offer = _base_loan(
        lender_name="KreditBee",
        lender_tier="nbfc_ml",
        foreclosure_fee_pct=4.0,
    )
    res = run_full_audit(offer)
    assert "असली" in res.headline_hi or "फ्लोटिंग" in res.voice_script_hi
    assert "कर्ज़ सच" in res.voice_script_hi
    assert "grievance@kreditbee.in" in res.dispute_kit.nodal_letter_en
    assert "https://cms.rbi.org.in" == res.dispute_kit.rbi_cms_url
    assert "30 days" in res.dispute_kit.nodal_letter_en
    assert "14448" in res.dispute_kit.escalation_note
    assert "not licensed financial or legal advice" in res.disclaimer_en


def test_verdict_levels_fair_caution_high_trap() -> None:
    fair = _base_loan(
        processing_fee=0.0,
        emi_amount=17583.17,
        advertised_rate_pct=10.0,
        foreclosure_fee_pct=0.0,
    )
    res_fair = run_full_audit(fair)
    assert res_fair.verdict_level == "FAIR_DISCLOSED"

    caution = _base_loan(
        lender_name="UnknownAppXYZ",
        processing_fee=0.0,
        emi_amount=17583.17,
        advertised_rate_pct=10.0,
    )
    res_caution = run_full_audit(caution)
    assert res_caution.verdict_level == "CAUTION"

    trap = _base_loan(
        audit_mode="no_cost_emi",
        principal_or_cash_price=79900.0,
        instant_discount_lost=4000.0,
        processing_fee=499.0,
        tenure_months=9,
        emi_amount=9200.0,
        advertised_rate_pct=0.0,
        advertised_rate_basis="no_cost_emi",
        emi_interest_gst_pct=18.0,
    )
    res_trap = run_full_audit(trap)
    assert res_trap.verdict_level == "HIGH_TRAP"
