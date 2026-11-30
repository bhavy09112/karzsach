"""Unit tests for pure deterministic XIRR/APR financial math (backend/forensics/xirr_apr.py)."""

from __future__ import annotations

import math

import pytest
from pydantic import ValidationError

from backend.forensics.models import OfferAuditInput
from backend.forensics.xirr_apr import (
    annualize_monthly_irr,
    calculate_offer_math,
    compute_fixed_foreclosure_breakeven,
    compute_reducing_emi,
    convert_flat_rate_to_reducing,
    solve_monthly_irr,
)


def _npv(rate: float, cashflows: list[float]) -> float:
    return sum(cf / ((1.0 + rate) ** t) for t, cf in enumerate(cashflows))


def test_pure_zero_apr_convergence() -> None:
    offer = OfferAuditInput(
        audit_mode="no_cost_emi",
        lender_name="HDFC Bank",
        principal_or_cash_price=60000.0,
        instant_discount_lost=0.0,
        processing_fee=0.0,
        fee_gst_pct=18.0,
        tenure_months=6,
        emi_amount=10000.0,
        advertised_rate_pct=0.0,
        advertised_rate_basis="no_cost_emi",
        emi_interest_gst_pct=18.0,
    )
    res = calculate_offer_math(offer)
    assert res.net_disbursed_effective == 60000.0
    assert res.total_paid_with_gst == 60000.0
    assert res.true_effective_apr_pct == 0.0
    assert res.nominal_reducing_apr_pct == 0.0
    assert res.apr_gap_pct == 0.0
    assert res.hidden_rupee_cost == 0.0


@pytest.mark.parametrize("target_effective_apr_pct", [0.0, 12.0, 24.0, 45.0, 100.0, 200.0, 300.0])
def test_newton_raphson_extreme_apr_convergence_up_to_300pct(
    target_effective_apr_pct: float,
) -> None:
    principal = 50000.0
    tenure = 12
    target_annual = target_effective_apr_pct / 100.0
    target_monthly = (1.0 + target_annual) ** (1.0 / 12.0) - 1.0
    if target_monthly == 0.0:
        emi = principal / tenure
    else:
        factor = (1.0 + target_monthly) ** tenure
        emi = principal * target_monthly * factor / (factor - 1.0)

    cashflows = [-principal] + [emi] * tenure
    solved_monthly = solve_monthly_irr(cashflows)
    eff_apr_pct, _ = annualize_monthly_irr(solved_monthly)

    assert math.isclose(eff_apr_pct, target_effective_apr_pct, abs_tol=1e-4)
    assert abs(_npv(solved_monthly, cashflows)) < 1e-6


def test_bisection_fallback_negative_and_predatory_cashflows() -> None:
    # Negative IRR (discount repayment below principal)
    neg_cfs = [-10000.0, 3000.0, 3000.0, 3000.0]
    r_neg = solve_monthly_irr(neg_cfs)
    assert r_neg < 0.0
    assert abs(_npv(r_neg, neg_cfs)) < 1e-7

    # High APR 2-month short digital loan (>300% effective APR)
    high_cfs = [-7500.0, 5000.0, 5000.0]
    r_high = solve_monthly_irr(high_cfs)
    eff_apr, _ = annualize_monthly_irr(r_high)
    assert eff_apr > 300.0
    assert abs(_npv(r_high, high_cfs)) < 1e-7


def test_flat_annual_14pct_to_reducing_apr() -> None:
    emi, eff_apr, nom_reducing = convert_flat_rate_to_reducing(
        principal=100000.0,
        tenure_months=12,
        rate_pct=14.0,
        basis="flat_annual",
        processing_fee=0.0,
    )
    assert emi == 9500.0
    assert math.isclose(nom_reducing, 24.91, abs_tol=0.02)
    assert math.isclose(eff_apr, 27.96, abs_tol=0.02)


def test_flat_monthly_1_5pct_to_reducing_apr() -> None:
    emi, eff_apr, nom_reducing = convert_flat_rate_to_reducing(
        principal=100000.0,
        tenure_months=24,
        rate_pct=1.5,
        basis="flat_monthly",
        processing_fee=0.0,
    )
    # 100k + (100k * 1.5% * 24 = 36k) = 136k / 24 = 5666.67
    assert math.isclose(emi, 5666.67, abs_tol=0.01)
    assert math.isclose(nom_reducing, 31.46, abs_tol=0.02)
    assert math.isclose(eff_apr, 36.41, abs_tol=0.02)
    assert eff_apr > nom_reducing


def test_nce_lost_4000_discount_299_fee_plus_18pct_emi_gst_subvented() -> None:
    # Real subvented No-Cost EMI where EMI*n == cash_price, bank subvention rate = 15% p.a.
    cash_price = 79900.0
    tenure = 9
    emi = cash_price / tenure  # 8877.777...
    offer = OfferAuditInput(
        audit_mode="no_cost_emi",
        lender_name="HDFC Bank",
        principal_or_cash_price=cash_price,
        instant_discount_lost=4000.0,
        processing_fee=299.0,
        fee_gst_pct=18.0,
        tenure_months=tenure,
        emi_amount=round(emi, 2),
        advertised_rate_pct=0.0,
        advertised_rate_basis="no_cost_emi",
        emi_interest_gst_pct=18.0,
        bank_subvention_interest_rate_pct=15.0,
    )
    res = calculate_offer_math(offer)

    # Processing fee incl GST = 299 * 1.18 = 352.82
    assert res.cost_breakdown.processing_fee_incl_gst == 352.82
    assert res.cost_breakdown.foregone_instant_discount == 4000.0
    # Effective net principal = 79900 - 4000 - 352.82 = 75547.18
    assert res.net_disbursed_effective == 75547.18

    # Monthly reducing-balance interest slices must decline strictly across 9 months
    assert len(res.schedule) == 9
    assert res.schedule[0].interest_component > res.schedule[-1].interest_component
    assert res.schedule[0].gst_on_interest > res.schedule[-1].gst_on_interest
    assert res.schedule[-1].closing_principal == 0.0

    # Independent closed-form check. The EMI is fixed at cash_price / n, so the financed
    # principal is the present value of that annuity at the bank's 15% p.a. subvention rate
    # (monthly 1.25%); total interest = n * EMI - PV. PV = 75,126.82, interest = 4,773.18.
    monthly = 0.15 / 12.0
    financed_pv = emi * (1.0 - (1.0 + monthly) ** (-tenure)) / monthly
    expected_interest = emi * tenure - financed_pv
    assert math.isclose(res.cost_breakdown.emi_interest_component, expected_interest, abs_tol=0.02)
    assert math.isclose(res.cost_breakdown.emi_interest_component, 4773.18, abs_tol=0.02)
    assert math.isclose(
        res.cost_breakdown.gst_on_emi_interest,
        res.cost_breakdown.emi_interest_component * 0.18,
        abs_tol=0.1,
    )
    # Independent bisection IRR over [-net, EMI + 18% GST on each month's interest]:
    # monthly IRR 1.3593% -> effective APR 17.59% (nominal 16.31%), against 0% advertised.
    assert math.isclose(res.true_effective_apr_pct, 17.59, abs_tol=0.02)
    assert res.true_effective_apr_pct > res.advertised_rate_pct + 15.0


def test_nce_explicit_interest_stream_matches_contract_breakdown() -> None:
    offer = OfferAuditInput(
        audit_mode="no_cost_emi",
        lender_name="HDFC Bank",
        principal_or_cash_price=79900.0,
        instant_discount_lost=4000.0,
        processing_fee=499.0,
        fee_gst_pct=18.0,
        tenure_months=9,
        emi_amount=9200.0,
        advertised_rate_pct=0.0,
        advertised_rate_basis="no_cost_emi",
        emi_interest_gst_pct=18.0,
    )
    res = calculate_offer_math(offer)
    assert res.net_disbursed_effective == 75311.18
    assert res.cost_breakdown.processing_fee_incl_gst == 588.82
    assert res.cost_breakdown.emi_interest_component == 2900.0
    assert res.cost_breakdown.gst_on_emi_interest == 522.0
    assert res.hidden_rupee_cost == 8010.82
    assert 27.0 < res.true_effective_apr_pct < 30.0


def test_reducing_schedule_balances_zero_out_and_gst_declines() -> None:
    emi = compute_reducing_emi(120000.0, 16.0, 12)
    offer = OfferAuditInput(
        audit_mode="personal_loan",
        lender_name="ICICI Bank",
        principal_or_cash_price=120000.0,
        processing_fee=1000.0,
        fee_gst_pct=18.0,
        tenure_months=12,
        emi_amount=emi,
        advertised_rate_pct=16.0,
        advertised_rate_basis="reducing_annual",
        emi_interest_gst_pct=0.0,
    )
    res = calculate_offer_math(offer)
    assert res.schedule[0].opening_principal == 120000.0
    assert res.schedule[-1].closing_principal == 0.0
    assert res.schedule[0].interest_component > res.schedule[-1].interest_component
    # With 1180 upfront fee, true APR must exceed advertised 16%
    assert res.true_effective_apr_pct > 16.0


def test_bundled_insurance_and_other_upfront_charges_increase_apr() -> None:
    base = OfferAuditInput(
        audit_mode="personal_loan",
        principal_or_cash_price=100000.0,
        tenure_months=12,
        emi_amount=9025.83,
        advertised_rate_pct=15.0,
        advertised_rate_basis="reducing_annual",
        emi_interest_gst_pct=0.0,
    )
    bundled = base.model_copy(
        update={"bundled_insurance": 2500.0, "upfront_other_charges": 500.0}
    )
    res_base = calculate_offer_math(base)
    res_bundled = calculate_offer_math(bundled)

    assert res_bundled.net_disbursed_effective == res_base.net_disbursed_effective - 3000.0
    assert res_bundled.hidden_rupee_cost == pytest.approx(
        res_base.hidden_rupee_cost + 3000.0, abs=0.02
    )
    assert res_bundled.true_effective_apr_pct > res_base.true_effective_apr_pct + 4.0


def test_foreclosure_breakeven_profitable_early_vs_unprofitable_late() -> None:
    emi_12 = compute_reducing_emi(100000.0, 18.0, 12)
    fee_early, save_early, be_month_early = compute_fixed_foreclosure_breakeven(
        remaining_principal=100000.0,
        emi_amount=emi_12,
        remaining_months=12,
        foreclosure_fee_pct=3.0,
        fee_gst_pct=18.0,
    )
    assert fee_early == 3540.0
    assert save_early > 5000.0
    assert be_month_early is not None and be_month_early >= 6

    # With only 2 months left on 100k at 18% p.a., remaining interest < 3540 fee
    emi_2 = compute_reducing_emi(100000.0, 18.0, 2)
    fee_late, save_late, be_month_late = compute_fixed_foreclosure_breakeven(
        remaining_principal=100000.0,
        emi_amount=emi_2,
        remaining_months=2,
        foreclosure_fee_pct=3.0,
        fee_gst_pct=18.0,
    )
    assert fee_late == 3540.0
    assert save_late < 0.0
    assert be_month_late is None


def test_invalid_negative_net_disbursed_rejected() -> None:
    with pytest.raises(ValidationError):
        OfferAuditInput(
            principal_or_cash_price=5000.0,
            instant_discount_lost=4000.0,
            processing_fee=1000.0,
            fee_gst_pct=18.0,
            tenure_months=3,
            emi_amount=2000.0,
        )


def test_solve_monthly_irr_validation_errors() -> None:
    with pytest.raises(ValueError):
        solve_monthly_irr([-1000.0])
    with pytest.raises(ValueError):
        solve_monthly_irr([1000.0, 500.0, 500.0])
    with pytest.raises(ValueError):
        solve_monthly_irr([-1000.0, 0.0, 0.0])
