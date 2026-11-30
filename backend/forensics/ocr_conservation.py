"""Deterministic screenshot OCR text parser and numeric conservation gate.

Designed for <100-word mobile EMI / loan checkout text (e.g., Rekognition DetectText):
parses Indian rupee formats, percentages, tenures, and lender tokens, then validates
mathematical conservation before running a full XIRR/APR audit.
"""

from __future__ import annotations

import re

from .audit import run_full_audit
from .dla_lookup import load_dla_registry
from .models import (
    AdvertisedRateBasis,
    ExtractedOfferFields,
    OcrConservationResult,
    OcrFieldOverrides,
    OfferAuditInput,
)
from .xirr_apr import annualize_monthly_irr, solve_monthly_irr

MAX_CREDIBLE_APR_PCT = 250.0
MIN_CREDIBLE_APR_PCT = 0.0
CONSERVATION_TOLERANCE_RATIO = 0.995

_NUM_PAT = r"(\d[\d,]*(?:\.\d{1,2})?)"
_CURR_PAT = r"(?:₹|rs\.?|inr)?\s*" + _NUM_PAT


def _to_float(token: str) -> float | None:
    """Parse Indian comma-formatted numeric string to float."""
    cleaned = token.replace(",", "").strip()
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def _extract_first_currency(patterns: tuple[str, ...], text: str) -> float | None:
    """Return first matched monetary value across prioritized regex patterns."""
    for pat in patterns:
        match = re.search(pat, text, flags=re.IGNORECASE)
        if match:
            val = _to_float(match.group(1))
            if val is not None:
                return val
    return None


def _extract_emi_and_tenure(text: str) -> tuple[float | None, int | None]:
    """Extract monthly EMI rupee amount and tenure in months from checkout OCR text."""
    emi_amount: float | None = None
    tenure_months: int | None = None

    # Pattern 1: "₹8,112 x 9 months" or "Rs 8112 * 9m" or "8,112 for 9 months"
    combo_a = re.search(
        _CURR_PAT
        + r"\s*(?:x|\*|for|@|/|per\s*month\s*for)\s*(\d{1,3})\s*(?:months?|mos?|m\b|emis?)",
        text,
        flags=re.IGNORECASE,
    )
    if combo_a:
        emi_amount = _to_float(combo_a.group(1))
        tenure_months = int(combo_a.group(2))

    # Pattern 2: "9 EMIs of ₹8,112" or "9 months @ ₹8,112"
    if emi_amount is None or tenure_months is None:
        combo_b = re.search(
            r"(\d{1,3})\s*(?:months?|mos?|emis?)\s*(?:of|@|:|-)?\s*" + _CURR_PAT,
            text,
            flags=re.IGNORECASE,
        )
        if combo_b:
            tenure_months = tenure_months or int(combo_b.group(1))
            emi_amount = emi_amount or _to_float(combo_b.group(2))

    # Pattern 3: Labeled EMI amount ("EMI: ₹8,112", "Monthly EMI Rs. 9,200/mo")
    if emi_amount is None:
        emi_amount = _extract_first_currency(
            (
                r"(?:monthly\s+)?emi(?:\s+amount)?\s*[:=\-]?\s*" + _CURR_PAT,
                _CURR_PAT + r"\s*(?:/\s*mo(?:nth)?|per\s+month|p\.?\s*m\.?)\b",
            ),
            text,
        )

    # Pattern 4: Labeled or standalone tenure ("Tenure: 9 months", "9 months")
    if tenure_months is None:
        tenure_match = re.search(
            r"(?:tenure|duration|plan|term)?\s*[:=\-]?\s*(\d{1,3})\s*(?:months?|mos?|emis?)\b",
            text,
            flags=re.IGNORECASE,
        )
        if tenure_match:
            tenure_months = int(tenure_match.group(1))

    return emi_amount, tenure_months


def _extract_rate_and_basis(text: str) -> tuple[float, AdvertisedRateBasis]:
    """Extract advertised interest rate and basis (NCE, flat monthly/annual, reducing)."""
    lower = text.lower()

    pm_match = re.search(
        r"(\d+(?:\.\d+)?)\s*%\s*(?:p\.?\s*m\.?|per\s*month)", lower
    )
    if pm_match:
        rate = float(pm_match.group(1))
        return rate, "flat_monthly"

    pa_match = re.search(
        r"(\d+(?:\.\d+)?)\s*%\s*(?:p\.?\s*a\.?|per\s*annum|apr|interest)", lower
    )
    if pa_match:
        rate = float(pa_match.group(1))
        if "flat" in lower:
            return rate, "flat_annual"
        if rate == 0.0 and ("no cost" in lower or "no-cost" in lower):
            return 0.0, "no_cost_emi"
        return rate, "reducing_annual"

    if "no cost" in lower or "no-cost" in lower or "0% emi" in lower or "0% interest" in lower:
        return 0.0, "no_cost_emi"

    return 0.0, "no_cost_emi"


def _extract_lender_name(text: str) -> str:
    """Detect known bank/NBFC/DLA lender names in screenshot text."""
    lower = re.sub(r"[^a-z0-9]+", " ", text.lower())
    # Check longer multi-word names/aliases first to avoid partial collisions
    candidates: list[tuple[int, str, str]] = []
    for entry in load_dla_registry():
        for alias in [entry.app_name, *entry.aliases]:
            norm_alias = re.sub(r"[^a-z0-9]+", " ", alias.lower()).strip()
            if len(norm_alias) >= 3:
                candidates.append((len(norm_alias), norm_alias, entry.app_name))

    candidates.sort(key=lambda item: -item[0])
    for _, norm_alias, display_name in candidates:
        if re.search(rf"\b{re.escape(norm_alias)}\b", lower):
            return display_name
    return ""


def parse_ocr_text(
    raw_ocr_text: str,
    overrides: OcrFieldOverrides | None = None,
) -> ExtractedOfferFields:
    """Parse raw mobile EMI/loan screenshot text into structured offer fields."""
    text = raw_ocr_text.strip()
    emi_amount, tenure_months = _extract_emi_and_tenure(text)

    cash_price = _extract_first_currency(
        (
            r"(?:cash\s*price|mrp|order\s*total|item\s*price|product\s*price|price|loan\s*amount|principal|amount)\s*[:=\-]?\s*"
            + _CURR_PAT,
        ),
        text,
    )
    if cash_price is None:
        # Fallback: largest rupee-prefixed value distinct from EMI
        rupee_vals = [
            _to_float(m.group(1))
            for m in re.finditer(r"(?:₹|rs\.?|inr)\s*" + _NUM_PAT, text, flags=re.I)
        ]
        filtered = [
            v for v in rupee_vals if v is not None and (emi_amount is None or abs(v - emi_amount) > 1.0)
        ]
        if filtered:
            cash_price = max(filtered)

    instant_discount_lost = (
        _extract_first_currency(
            (
                r"(?:instant\s*(?:bank\s*)?discount(?:\s*lost)?|discount\s*(?:lost|foregone)|cashback\s*lost)\s*[:=\-]?\s*"
                + _CURR_PAT,
            ),
            text,
        )
        or 0.0
    )

    processing_fee = (
        _extract_first_currency(
            (
                r"(?:processing\s*fee|proc\.?\s*fee|convenience\s*fee|doc(?:umentation)?\s*fee|pf)\s*[:=\-]?\s*"
                + _CURR_PAT,
            ),
            text,
        )
        or 0.0
    )

    bundled_insurance = (
        _extract_first_currency(
            (
                r"(?:bundled\s*insurance|insurance|credit\s*shield|loan\s*protect)\s*[:=\-]?\s*"
                + _CURR_PAT,
            ),
            text,
        )
        or 0.0
    )

    gst_match = re.search(r"(\d+(?:\.\d+)?)\s*%\s*gst", text, flags=re.IGNORECASE)
    gst_pct = float(gst_match.group(1)) if gst_match else 18.0

    advertised_rate_pct, rate_basis = _extract_rate_and_basis(text)
    lender_name = _extract_lender_name(text)

    fields = ExtractedOfferFields(
        cash_price=cash_price,
        instant_discount_lost=instant_discount_lost,
        emi_amount=emi_amount,
        tenure_months=tenure_months,
        processing_fee=processing_fee,
        fee_gst_pct=gst_pct,
        emi_interest_gst_pct=gst_pct,
        advertised_rate_pct=advertised_rate_pct,
        advertised_rate_basis=rate_basis,
        bundled_insurance=bundled_insurance,
        lender_name=lender_name,
    )

    if overrides is None:
        return fields

    update_data = overrides.model_dump(exclude_none=True)
    return fields.model_copy(update=update_data)


def _compute_confidence(extracted: ExtractedOfferFields, suspicious: list[str]) -> float:
    """Compute heuristic extraction confidence score in [0.0, 1.0]."""
    score = 0.25
    if extracted.cash_price is not None:
        score += 0.25
    if extracted.emi_amount is not None:
        score += 0.25
    if extracted.tenure_months is not None:
        score += 0.15
    if extracted.lender_name:
        score += 0.10
    penalty = 0.20 * min(len(suspicious), 3)
    return round(max(0.05, min(0.98, score - penalty)), 2)


def audit_screenshot_text(
    raw_ocr_text: str,
    overrides: OcrFieldOverrides | None = None,
) -> OcrConservationResult:
    """Parse OCR text, execute Numeric Conservation Gate, and audit if conserved."""
    extracted = parse_ocr_text(raw_ocr_text, overrides=overrides)
    suspicious: list[str] = []
    warnings: list[str] = []

    if extracted.cash_price is None or extracted.cash_price <= 0.0:
        suspicious.append("cash_price")
        warnings.append("Missing or invalid cash price / principal.")
    if extracted.emi_amount is None or extracted.emi_amount <= 0.0:
        suspicious.append("emi_amount")
        warnings.append("Missing or invalid monthly EMI amount.")
    if extracted.tenure_months is None or extracted.tenure_months <= 0:
        suspicious.append("tenure_months")
        warnings.append("Missing or invalid tenure in months.")

    if suspicious:
        return OcrConservationResult(
            ocr_status="NEEDS_CONFIRM",
            confidence=_compute_confidence(extracted, suspicious),
            extracted=extracted,
            suspicious_fields=suspicious,
            warnings=warnings,
            conservation_passed=False,
            audit=None,
        )

    assert extracted.cash_price is not None
    assert extracted.emi_amount is not None
    assert extracted.tenure_months is not None

    upfront_cost = (
        extracted.processing_fee * (1.0 + extracted.fee_gst_pct / 100.0)
        + extracted.bundled_insurance
    )
    net_principal = extracted.cash_price - extracted.instant_discount_lost - upfront_cost
    total_emi_outflow = extracted.emi_amount * extracted.tenure_months

    if net_principal <= 0.0:
        suspicious.extend(["cash_price", "instant_discount_lost", "processing_fee"])
        warnings.append(
            "Net effective principal <= 0 after discount and upfront fees; verify OCR numbers."
        )

    if extracted.tenure_months > 1 and extracted.emi_amount > extracted.cash_price:
        suspicious.extend(["emi_amount", "cash_price"])
        warnings.append("Monthly EMI exceeds full cash price for multi-month tenure.")

    if (
        net_principal > 0.0
        and (total_emi_outflow + upfront_cost) < net_principal * CONSERVATION_TOLERANCE_RATIO
    ):
        suspicious.extend(["emi_amount", "tenure_months", "cash_price"])
        warnings.append(
            f"Conservation check failed: EMI*tenure+upfront (₹{total_emi_outflow + upfront_cost:,.2f}) "
            f"< net_principal (₹{net_principal:,.2f})."
        )

    implied_apr_pct: float | None = None
    if net_principal > 0.0 and not suspicious:
        try:
            monthly_irr = solve_monthly_irr(
                [-net_principal] + [extracted.emi_amount] * extracted.tenure_months
            )
            eff_apr, _ = annualize_monthly_irr(monthly_irr)
            implied_apr_pct = round(eff_apr, 2)
            if not (MIN_CREDIBLE_APR_PCT <= implied_apr_pct <= MAX_CREDIBLE_APR_PCT):
                suspicious.extend(["emi_amount", "tenure_months", "cash_price"])
                warnings.append(
                    f"Implied APR ({implied_apr_pct:.2f}%) is outside credible 0%–250% conservation bounds."
                )
        except ValueError as exc:
            suspicious.extend(["emi_amount", "cash_price"])
            warnings.append(f"Cashflow solver failed conservation check: {exc}")

    deduped_suspicious = list(dict.fromkeys(suspicious))
    if deduped_suspicious:
        return OcrConservationResult(
            ocr_status="NEEDS_CONFIRM",
            confidence=_compute_confidence(extracted, deduped_suspicious),
            extracted=extracted,
            suspicious_fields=deduped_suspicious,
            warnings=warnings,
            implied_apr_pct=implied_apr_pct,
            total_outflow=round(total_emi_outflow, 2),
            net_principal=round(net_principal, 2),
            conservation_passed=False,
            audit=None,
        )

    offer = OfferAuditInput(
        audit_mode=(
            "flat_rate_check"
            if extracted.advertised_rate_basis in ("flat_monthly", "flat_annual")
            else "no_cost_emi"
        ),
        lender_name=extracted.lender_name,
        principal_or_cash_price=extracted.cash_price,
        instant_discount_lost=extracted.instant_discount_lost,
        processing_fee=extracted.processing_fee,
        fee_gst_pct=extracted.fee_gst_pct,
        bundled_insurance=extracted.bundled_insurance,
        tenure_months=extracted.tenure_months,
        emi_amount=extracted.emi_amount,
        advertised_rate_pct=extracted.advertised_rate_pct,
        advertised_rate_basis=extracted.advertised_rate_basis,
        emi_interest_gst_pct=extracted.emi_interest_gst_pct,
        category="ecommerce_nce",
    )
    audit_result = run_full_audit(offer)

    return OcrConservationResult(
        ocr_status="CONSERVATION_OK",
        confidence=_compute_confidence(extracted, []),
        extracted=extracted,
        suspicious_fields=[],
        warnings=[],
        implied_apr_pct=audit_result.math.true_effective_apr_pct,
        total_outflow=round(total_emi_outflow, 2),
        net_principal=round(net_principal, 2),
        conservation_passed=True,
        audit=audit_result,
    )
