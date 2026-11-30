"""Pure deterministic financial math for KarzSach v2 (ZERO LLM calls).

Implements safeguarded Newton-Raphson IRR with bisection bracket fallback,
Indian credit-card No-Cost EMI monthly reducing-balance interest/GST slicing,
flat-rate to reducing-balance APR conversion, and foreclosure break-even math.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from .models import (
    CostBreakdown,
    MathAuditResult,
    MonthlyInstallmentBreakdown,
    OfferAuditInput,
)

MONTHS_PER_YEAR = 12
MIN_MONTHLY_RATE = -0.95
MAX_MONTHLY_RATE_CAP = 10.0


def _npv_and_derivative(rate: float, cashflows: Sequence[float]) -> tuple[float, float]:
    """Compute NPV and d(NPV)/dr at monthly discount rate `rate`."""
    base = 1.0 + rate
    if base <= 0.0:
        raise ValueError("Discount factor (1 + rate) must remain strictly positive.")
    npv = cashflows[0]
    derivative = 0.0
    discount = 1.0
    for period in range(1, len(cashflows)):
        discount *= base
        cf = cashflows[period]
        npv += cf / discount
        derivative -= period * cf / (discount * base)
    return npv, derivative


def _bracket_irr(cashflows: Sequence[float]) -> tuple[float, float]:
    """Find strict sign-changing bracket [lo, hi] where f(lo) >= 0 >= f(hi)."""
    f_zero, _ = _npv_and_derivative(0.0, cashflows)
    if f_zero > 0.0:
        lo = 0.0
        hi = 0.02
        while hi < MAX_MONTHLY_RATE_CAP:
            f_hi, _ = _npv_and_derivative(hi, cashflows)
            if f_hi <= 0.0:
                return lo, hi
            lo = hi
            hi *= 2.0
        raise ValueError("Cashflow IRR exceeds supported mathematical upper bound.")

    hi = 0.0
    lo = -0.02
    while lo > MIN_MONTHLY_RATE:
        f_lo, _ = _npv_and_derivative(lo, cashflows)
        if f_lo >= 0.0:
            return lo, hi
        hi = lo
        lo = max(MIN_MONTHLY_RATE, lo * 2.0 - 0.02)
    f_min, _ = _npv_and_derivative(MIN_MONTHLY_RATE, cashflows)
    if f_min >= 0.0:
        return MIN_MONTHLY_RATE, hi
    raise ValueError("Cashflow IRR falls below supported lower bound.")


def solve_monthly_irr(
    cashflows: Sequence[float],
    tol: float = 1e-12,
    max_iter: int = 120,
) -> float:
    """Solve monthly IRR via safeguarded Newton-Raphson with bisection fallback.

    Guaranteed to converge whenever cashflows[0] < 0 and sum(cashflows[1:]) > 0
    for any APR from negative discounts through 0% up to >300% APR.
    """
    if len(cashflows) < 2:
        raise ValueError("At least two cashflows (t=0 and t=1) are required.")
    if cashflows[0] >= 0.0:
        raise ValueError("Initial cashflow CF_0 must be negative (net disbursement).")
    if sum(cashflows[1:]) <= 0.0:
        raise ValueError("Sum of repayment cashflows must be positive.")

    scale = max(1.0, abs(cashflows[0]))
    f_zero, _ = _npv_and_derivative(0.0, cashflows)
    if abs(f_zero) <= 1e-12 * scale:
        return 0.0

    lo, hi = _bracket_irr(cashflows)
    guess = 0.5 * (lo + hi)

    for _ in range(max_iter):
        val, deriv = _npv_and_derivative(guess, cashflows)
        if abs(val) <= tol * scale:
            return guess
        if val > 0.0:
            lo = guess
        else:
            hi = guess
        if abs(hi - lo) <= tol:
            return 0.5 * (lo + hi)

        next_guess = 0.5 * (lo + hi)
        if abs(deriv) > 1e-15:
            newton_candidate = guess - val / deriv
            if lo < newton_candidate < hi:
                next_guess = newton_candidate
        guess = next_guess

    return 0.5 * (lo + hi)


def annualize_monthly_irr(monthly_rate: float) -> tuple[float, float]:
    """Convert monthly IRR to (effective_annual_xirr_pct, nominal_annual_irr_pct)."""
    effective_apr_pct = ((1.0 + monthly_rate) ** MONTHS_PER_YEAR - 1.0) * 100.0
    nominal_apr_pct = monthly_rate * MONTHS_PER_YEAR * 100.0
    return effective_apr_pct, nominal_apr_pct


def compute_reducing_emi(
    principal: float,
    annual_reducing_rate_pct: float,
    tenure_months: int,
) -> float:
    """Compute standard monthly reducing-balance EMI."""
    if tenure_months <= 0:
        raise ValueError("tenure_months must be positive.")
    if annual_reducing_rate_pct <= 0.0:
        return principal / tenure_months
    r_m = annual_reducing_rate_pct / (MONTHS_PER_YEAR * 100.0)
    factor = (1.0 + r_m) ** tenure_months
    return principal * r_m * factor / (factor - 1.0)


def convert_flat_rate_to_reducing(
    principal: float,
    tenure_months: int,
    rate_pct: float,
    basis: Literal["flat_monthly", "flat_annual"],
    processing_fee: float = 0.0,
    fee_gst_pct: float = 18.0,
) -> tuple[float, float, float]:
    """Convert flat monthly/annual interest rate to (emi, effective_apr_pct, nominal_reducing_pct)."""
    if principal <= 0.0 or tenure_months <= 0:
        raise ValueError("principal and tenure_months must be positive.")
    monthly_flat = (rate_pct / 100.0) if basis == "flat_monthly" else (rate_pct / 1200.0)
    total_flat_interest = principal * monthly_flat * tenure_months
    emi = (principal + total_flat_interest) / tenure_months
    upfront_fee = processing_fee * (1.0 + fee_gst_pct / 100.0)
    net_disbursed = principal - upfront_fee
    if net_disbursed <= 0.0:
        raise ValueError("Upfront fees exceed principal.")
    monthly_irr = solve_monthly_irr([-net_disbursed] + [emi] * tenure_months)
    effective_apr_pct, nominal_apr_pct = annualize_monthly_irr(monthly_irr)
    return round(emi, 2), round(effective_apr_pct, 2), round(nominal_apr_pct, 2)


def _derive_base_emi(offer: OfferAuditInput) -> float:
    """Resolve monthly base EMI from explicit input or advertised rate basis."""
    if offer.emi_amount > 0.0:
        return offer.emi_amount
    if offer.advertised_rate_basis in ("flat_monthly", "flat_annual"):
        monthly_flat = (
            offer.advertised_rate_pct / 100.0
            if offer.advertised_rate_basis == "flat_monthly"
            else offer.advertised_rate_pct / 1200.0
        )
        total_interest = offer.principal_or_cash_price * monthly_flat * offer.tenure_months
        return (offer.principal_or_cash_price + total_interest) / offer.tenure_months
    if offer.advertised_rate_basis == "reducing_annual":
        return compute_reducing_emi(
            offer.principal_or_cash_price,
            offer.advertised_rate_pct,
            offer.tenure_months,
        )
    return offer.principal_or_cash_price / offer.tenure_months


def _build_amortization_schedule(
    principal_or_cash_price: float,
    emi_base: float,
    tenure_months: int,
    emi_interest_gst_pct: float,
    bank_subvention_interest_rate_pct: float | None,
) -> tuple[list[MonthlyInstallmentBreakdown], float, list[float]]:
    """Compute exact monthly reducing-balance interest & GST slices across all n months.

    Returns (schedule, total_interest_exact, unrounded_gst_per_month).
    """
    total_base_emi = emi_base * tenure_months
    has_subvention_rate = (
        bank_subvention_interest_rate_pct is not None
        and bank_subvention_interest_rate_pct > 0.0
    )
    # Allow integer/paise EMI rounding around cash_price when subvention rate is explicitly supplied
    rounding_margin = float(tenure_months) if has_subvention_rate else 1e-6
    borrower_pays_interest = total_base_emi > principal_or_cash_price + rounding_margin

    if borrower_pays_interest:
        monthly_rate = solve_monthly_irr(
            [-principal_or_cash_price] + [emi_base] * tenure_months
        )
        opening = principal_or_cash_price
    elif has_subvention_rate and bank_subvention_interest_rate_pct is not None:
        monthly_rate = bank_subvention_interest_rate_pct / (MONTHS_PER_YEAR * 100.0)
        opening = (
            emi_base
            * (1.0 - (1.0 + monthly_rate) ** (-tenure_months))
            / monthly_rate
        )
    else:
        monthly_rate = 0.0
        opening = principal_or_cash_price

    schedule: list[MonthlyInstallmentBreakdown] = []
    unrounded_gst_per_month: list[float] = []
    total_interest_exact = 0.0
    gst_multiplier = emi_interest_gst_pct / 100.0
    balance = opening

    for month in range(1, tenure_months + 1):
        interest_slice = balance * monthly_rate if monthly_rate > 0.0 else 0.0
        principal_slice = emi_base - interest_slice
        closing = max(0.0, balance - principal_slice)
        if month == tenure_months and abs(closing) < 0.05:
            closing = 0.0
        gst_slice = interest_slice * gst_multiplier
        total_interest_exact += interest_slice
        unrounded_gst_per_month.append(gst_slice)
        schedule.append(
            MonthlyInstallmentBreakdown(
                month=month,
                opening_principal=round(balance, 2),
                emi_base=round(emi_base, 2),
                interest_component=round(interest_slice, 2),
                principal_component=round(principal_slice, 2),
                gst_on_interest=round(gst_slice, 2),
                total_monthly_outflow=round(emi_base + gst_slice, 2),
                closing_principal=round(closing, 2),
            )
        )
        balance = closing

    return schedule, total_interest_exact, unrounded_gst_per_month


def _advertised_annual_rate_pct(offer: OfferAuditInput) -> float:
    """Normalize advertised rate to annualized percentage."""
    if offer.advertised_rate_basis == "flat_monthly":
        return round(offer.advertised_rate_pct * MONTHS_PER_YEAR, 2)
    return round(offer.advertised_rate_pct, 2)


def calculate_offer_math(offer: OfferAuditInput) -> MathAuditResult:
    """Run deterministic cashflow XIRR/APR and cost breakdown for a loan or EMI offer."""
    emi_base = _derive_base_emi(offer)
    schedule, total_interest_exact, unrounded_gst_per_month = _build_amortization_schedule(
        principal_or_cash_price=offer.principal_or_cash_price,
        emi_base=emi_base,
        tenure_months=offer.tenure_months,
        emi_interest_gst_pct=offer.emi_interest_gst_pct,
        bank_subvention_interest_rate_pct=offer.bank_subvention_interest_rate_pct,
    )

    processing_fee_incl_gst = offer.processing_fee * (1.0 + offer.fee_gst_pct / 100.0)
    upfront_charges = (
        processing_fee_incl_gst + offer.bundled_insurance + offer.upfront_other_charges
    )
    cash_alt_value = offer.principal_or_cash_price - offer.instant_discount_lost
    net_disbursed_effective = cash_alt_value - upfront_charges
    if net_disbursed_effective <= 0.0:
        raise ValueError("Net effective disbursed amount must be strictly positive.")

    gst_on_emi_interest = sum(unrounded_gst_per_month)
    cashflows = [-net_disbursed_effective] + [
        emi_base + gst_t for gst_t in unrounded_gst_per_month
    ]
    monthly_irr = solve_monthly_irr(cashflows)
    true_effective_apr_pct, nominal_reducing_apr_pct = annualize_monthly_irr(monthly_irr)

    total_paid_with_gst = upfront_charges + sum(cashflows[1:])
    hidden_rupee_cost = total_paid_with_gst - cash_alt_value
    adv_annual_pct = _advertised_annual_rate_pct(offer)

    breakdown = CostBreakdown(
        foregone_instant_discount=round(offer.instant_discount_lost, 2),
        processing_fee_incl_gst=round(processing_fee_incl_gst, 2),
        emi_interest_component=round(total_interest_exact, 2),
        gst_on_emi_interest=round(gst_on_emi_interest, 2),
        bundled_insurance=round(offer.bundled_insurance, 2),
        upfront_other_charges=round(offer.upfront_other_charges, 2),
        emi_excess_over_price=round(
            emi_base * offer.tenure_months - offer.principal_or_cash_price, 2
        ),
    )

    return MathAuditResult(
        net_disbursed_effective=round(net_disbursed_effective, 2),
        total_paid_with_gst=round(total_paid_with_gst, 2),
        advertised_rate_pct=round(offer.advertised_rate_pct, 2),
        advertised_annual_rate_pct=adv_annual_pct,
        true_effective_apr_pct=round(true_effective_apr_pct, 2),
        nominal_reducing_apr_pct=round(nominal_reducing_apr_pct, 2),
        apr_gap_pct=round(true_effective_apr_pct - adv_annual_pct, 2),
        hidden_rupee_cost=round(hidden_rupee_cost, 2),
        cost_breakdown=breakdown,
        schedule=schedule,
    )


def compute_fixed_foreclosure_breakeven(
    remaining_principal: float,
    emi_amount: float,
    remaining_months: int,
    foreclosure_fee_pct: float,
    fee_gst_pct: float = 18.0,
    annual_reducing_rate_pct: float | None = None,
) -> tuple[float, float, int | None]:
    """Compute exact foreclosure fee + GST, net saving, and break-even month.

    Returns (foreclosure_fee_incl_gst, net_saving_rupees, break_even_month).
    `break_even_month` is the 1-indexed month of the remaining horizon up to which
    foreclosing still produces a net positive rupee saving (i.e., future interest
    avoided exceeds the foreclosure fee + GST), or None if foreclosing today already
    costs more than remaining interest.
    """
    if remaining_principal <= 0.0 or remaining_months <= 0:
        return 0.0, 0.0, None

    fee_incl_gst = (
        remaining_principal
        * (foreclosure_fee_pct / 100.0)
        * (1.0 + fee_gst_pct / 100.0)
    )

    if emi_amount > 0.0 and emi_amount * remaining_months > remaining_principal:
        monthly_rate = solve_monthly_irr(
            [-remaining_principal] + [emi_amount] * remaining_months
        )
        effective_emi = emi_amount
    elif annual_reducing_rate_pct is not None and annual_reducing_rate_pct > 0.0:
        monthly_rate = annual_reducing_rate_pct / (MONTHS_PER_YEAR * 100.0)
        effective_emi = compute_reducing_emi(
            remaining_principal, annual_reducing_rate_pct, remaining_months
        )
    else:
        return round(fee_incl_gst, 2), round(-fee_incl_gst, 2), None

    balance = remaining_principal
    monthly_interests: list[float] = []
    for _ in range(remaining_months):
        interest_t = balance * monthly_rate
        monthly_interests.append(interest_t)
        balance = max(0.0, balance - (effective_emi - interest_t))

    total_remaining_interest = sum(monthly_interests)
    net_saving_today = total_remaining_interest - fee_incl_gst

    if fee_incl_gst <= 0.0:
        return 0.0, round(net_saving_today, 2), 1
    if net_saving_today <= 0.0:
        return round(fee_incl_gst, 2), round(net_saving_today, 2), None

    # Find latest month k (1-indexed) where remaining future interest from month k..N
    # still covers the foreclosure fee + GST on that month's opening balance.
    break_even_month: int | None = None
    bal = remaining_principal
    for month_idx in range(1, remaining_months + 1):
        future_interest_from_here = sum(monthly_interests[month_idx - 1 :])
        fee_if_closed_at_month = (
            bal * (foreclosure_fee_pct / 100.0) * (1.0 + fee_gst_pct / 100.0)
        )
        if future_interest_from_here > fee_if_closed_at_month:
            break_even_month = month_idx
        bal = max(0.0, bal - (effective_emi - monthly_interests[month_idx - 1]))

    return (
        round(fee_incl_gst, 2),
        round(net_saving_today, 2),
        break_even_month,
    )
