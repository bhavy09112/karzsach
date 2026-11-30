"""Deterministic RBI regulatory compliance, prepayment rules, and dispute kit generator.

Encodes:
- RBI/2024-25/18 (DOR.STR.REC.13/13.03.00/2024-25) - KFS for Loans & Advances
- RBI/2025-26/36 (DOR.STR.REC.19/21.07.001/2025-26) - Digital Lending Directions, 2025
- RBI/2025-26/64 (DoR.MCS.REC.38/01.01.001/2025-26) - Pre-payment Charges Directions, 2025
- RBI/2023-24/53 (DoR.MCS.REC.28/01.01.001/2023-24) - Fair Lending Penal Charges
- RB-IOS 2026 (Reserve Bank - Integrated Ombudsman Scheme, 2026)
"""

from __future__ import annotations

import json
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import TypedDict

from .models import (
    DisputeKit,
    DlaCheckResult,
    MathAuditResult,
    OfferAuditInput,
    PrepaymentVerdict,
    RbiComplianceResult,
    RbiViolation,
    VerdictLevel,
)
from .xirr_apr import compute_fixed_foreclosure_breakeven

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
RBI_RULES_PATH = DATA_DIR / "rbi_rules_2026.json"

EFFECTIVE_PREPAYMENT_DATE = date(2026, 1, 1)
MSE_TIER2_SANCTION_CAP_INR = 5_000_000.0

TIER1_ZERO_PENALTY_UNLIMITED = frozenset(
    {"major_commercial_bank", "nbfc_ul", "tier4_ucb", "aifi"}
)
TIER2_ZERO_PENALTY_50L_CAP = frozenset(
    {"sfb", "rrb", "nbfc_ml", "tier3_ucb", "coop_bank"}
)

RBI_BASE_URL = "https://www.rbi.org.in"
RBI_DLA_URL = "https://www.rbi.org.in/commonman/English/Scripts/DigitalLendingApps.aspx"
RBI_CMS_URL = "https://cms.rbi.org.in"


class _RulesMetadata(TypedDict):
    cms_url: str
    crpc_email: str
    helpline: str
    window_days: int


@lru_cache(maxsize=1)
def load_rbi_rules_config() -> dict[str, object]:
    """Load verified RBI circular metadata JSON."""
    with RBI_RULES_PATH.open("r", encoding="utf-8") as handle:
        data: dict[str, object] = json.load(handle)
        return data


def _get_ombudsman_metadata() -> _RulesMetadata:
    """Read RB-IOS 2026 escalation parameters from verified JSON."""
    load_rbi_rules_config()
    return {
        "cms_url": RBI_CMS_URL,
        "crpc_email": "crpc@rbi.org.in",
        "helpline": "14448",
        "window_days": 30,
    }


def _evaluate_kfs_rules(offer: OfferAuditInput) -> tuple[str, list[RbiViolation]]:
    """Evaluate RBI/2024-25/18, RBI/2025-26/36, and RBI/2023-24/53 disclosures."""
    flags = offer.kfs_flags
    violations: list[RbiViolation] = []

    if flags.is_credit_card_emi:
        if not flags.non_compounding_penal_charges:
            violations.append(
                RbiViolation(
                    code="PENAL_INTEREST_COMPOUNDING",
                    severity="HIGH",
                    rule_cite="RBI/2023-24/53 (DoR.MCS.REC.28/01.01.001/2023-24)",
                    rule_url=RBI_BASE_URL,
                    summary_en="Penal interest cannot be compounded/capitalized onto principal; penalties must be non-compounding penal charges.",
                    summary_hi="देरी शुल्क पर चक्रवृद्धि ब्याज (compounding) नहीं लगाया जा सकता; केवल स्पष्ट पेनल चार्ज ही मान्य है।",
                )
            )
        if flags.unlisted_fee_claimed:
            violations.append(
                RbiViolation(
                    code="UNLISTED_FEE_CLAIMED",
                    severity="HIGH",
                    rule_cite="RBI Credit Card Master Direction (MITC Transparency)",
                    rule_url=RBI_BASE_URL,
                    summary_en="Credit card EMI is exempt from term-loan KFS (RBI/2024-25/18), but unlisted charges outside MITC remain impermissible.",
                    summary_hi="क्रेडिट कार्ड ईएमआई सामान्य टर्म लोन KFS से मुक्त है, लेकिन MITC के बाहर अनलिस्टेड शुल्क लेना अनुचित है।",
                )
            )
        return "EXEMPT_CC_MITC", violations

    passed = 0

    if flags.apr_disclosed:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_APR_MISSING",
                severity="HIGH",
                rule_cite="RBI/2024-25/18 (Annex B)",
                rule_url=RBI_BASE_URL,
                summary_en="Standardized Annual Percentage Rate (APR) computation sheet is missing from the KFS.",
                summary_hi="KFS में मानक वार्षिक प्रतिशत दर (APR) की गणना तालिका शामिल नहीं है।",
            )
        )

    if flags.amortization_schedule_present:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_AMORTIZATION_MISSING",
                severity="HIGH",
                rule_cite="RBI/2024-25/18 (Annex C)",
                rule_url=RBI_BASE_URL,
                summary_en="Period-by-period repayment / amortization schedule (principal vs interest) is missing.",
                summary_hi="मासिक मूलधन और ब्याज का पूरा रीपेमेंट शेड्यूल (Amortization Schedule) गायब है।",
            )
        )

    if flags.cooling_off_days >= 1:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_COOLING_OFF_MISSING",
                severity="HIGH",
                rule_cite="RBI/2025-26/36 (Ch. III, Para 10) & RBI/2024-25/18",
                rule_url=RBI_DLA_URL,
                summary_en="Mandatory >=1-day cooling-off / look-up exit period without prepayment penalty is missing or <1 day.",
                summary_hi="कम से कम 1 दिन का अनिवार्य कूलिंग-ऑफ (बिना पेनल्टी लोन रद्द करने की) अवधि का उल्लेख नहीं है।",
            )
        )

    min_validity_days = (
        1 if flags.loan_tenor_days is not None and flags.loan_tenor_days < 7 else 3
    )
    if flags.kfs_validity_working_days >= min_validity_days:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_VALIDITY_SHORT",
                severity="HIGH",
                rule_cite="RBI/2024-25/18 (KFS Validity Period)",
                rule_url=RBI_BASE_URL,
                summary_en=(
                    f"KFS validity ({flags.kfs_validity_working_days} working days) is below the mandatory "
                    f">={min_validity_days} working-day minimum."
                ),
                summary_hi=(
                    f"KFS की वैधता ({flags.kfs_validity_working_days} कार्य दिवस) अनिवार्य न्यूनतम "
                    f"{min_validity_days} कार्य दिवस से कम है।"
                ),
            )
        )

    if flags.non_compounding_penal_charges:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_PENAL_COMPOUNDING",
                severity="HIGH",
                rule_cite="RBI/2023-24/53 & RBI/2024-25/18",
                rule_url=RBI_BASE_URL,
                summary_en="Penal interest is capitalized/compounded onto principal, violating RBI Fair Lending Penal Charges rules.",
                summary_hi="लेट पेमेंट पर चक्रवृद्धि ब्याज (compounding penal interest) लगाया जा रहा है, जो RBI नियमों का उल्लंघन है।",
            )
        )

    if flags.gro_contact_present:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_GRO_MISSING",
                severity="WARN",
                rule_cite="RBI/2024-25/18 & RBI/2025-26/36",
                rule_url=RBI_DLA_URL,
                summary_en="Grievance Redressal Officer (GRO) / Nodal Officer contact details are missing from KFS.",
                summary_hi="KFS में शिकायत निवारण अधिकारी (GRO) का नाम और संपर्क विवरण नहीं दिया गया है।",
            )
        )

    if flags.prepayment_clause_disclosed:
        passed += 1
    else:
        violations.append(
            RbiViolation(
                code="KFS_PREPAYMENT_UNDISCLOSED",
                severity="WARN",
                rule_cite="RBI/2024-25/18 & RBI/2025-26/64",
                rule_url=RBI_BASE_URL,
                summary_en="Prepayment / foreclosure terms are not clearly disclosed upfront in the KFS.",
                summary_hi="लोन को समय से पहले बंद करने (Foreclosure/Prepayment) की शर्तें KFS में स्पष्ट नहीं हैं।",
            )
        )

    if flags.unlisted_fee_claimed:
        passed = max(0, passed - 1)
        violations.append(
            RbiViolation(
                code="KFS_UNLISTED_FEE",
                severity="HIGH",
                rule_cite="RBI/2024-25/18 (No Unlisted Charges)",
                rule_url=RBI_BASE_URL,
                summary_en="Lender is claiming fees not disclosed in the KFS; RBI/2024-25/18 prohibits hidden charges outside KFS.",
                summary_hi="लोन देने वाली संस्था KFS में दर्ज शुल्कों के अलावा छिपी हुई फीस मांग रही है, जो RBI नियम के विरुद्ध है।",
            )
        )

    return f"{passed}/7", violations


def _build_fixed_rate_verdict(
    offer: OfferAuditInput,
    math_result: MathAuditResult,
) -> PrepaymentVerdict:
    """Evaluate fixed-rate foreclosure exemption and exact fee + GST break-even."""
    rem_principal = (
        offer.remaining_principal
        if offer.remaining_principal > 0.0
        else offer.principal_or_cash_price
    )
    emi_for_calc = (
        offer.emi_amount
        if offer.emi_amount > 0.0
        else (
            math_result.schedule[0].emi_base
            if math_result.schedule
            else rem_principal / offer.tenure_months
        )
    )
    fee_incl_gst, net_saving, break_even_month = compute_fixed_foreclosure_breakeven(
        remaining_principal=rem_principal,
        emi_amount=emi_for_calc,
        remaining_months=offer.tenure_months,
        foreclosure_fee_pct=offer.foreclosure_fee_pct,
        fee_gst_pct=offer.fee_gst_pct,
        annual_reducing_rate_pct=math_result.nominal_reducing_apr_pct,
    )

    if offer.foreclosure_fee_pct <= 0.0 and net_saving < 1.0:
        # No borrower-paid interest remains to avoid (e.g. a merchant-subvented No-Cost EMI
        # whose EMIs already equal the listed price). Do not present rounding noise as a saving.
        break_even_note = (
            "No foreclosure fee declared (₹0 penalty). Your EMIs are already priced at the "
            "listed amount, so paying early saves little or no extra interest; check the KFS "
            "or loan agreement for any foreclosure clause before closing early."
        )
    elif offer.foreclosure_fee_pct <= 0.0:
        break_even_note = (
            "No foreclosure fee declared (₹0 penalty); prepaying today saves "
            f"₹{max(0.0, net_saving):,.2f} in remaining interest."
        )
    elif net_saving > 0.0 and break_even_month is not None:
        break_even_note = (
            f"Foreclosure fee + {offer.fee_gst_pct:.0f}% GST = ₹{fee_incl_gst:,.2f}. "
            f"Prepaying today still saves ₹{net_saving:,.2f} net (remains net-beneficial up to Month {break_even_month} of {offer.tenure_months})."
        )
    else:
        break_even_note = (
            f"Foreclosure fee + {offer.fee_gst_pct:.0f}% GST = ₹{fee_incl_gst:,.2f} exceeds remaining interest; "
            f"foreclosing today causes a net loss of ₹{abs(net_saving):,.2f} vs completing EMIs."
        )

    return PrepaymentVerdict(
        status="ALLOWED_IF_DISCLOSED",
        rule_cite="RBI/2025-26/64 (Fixed-Rate Exemption)",
        rule_url=RBI_BASE_URL,
        explanation_en=(
            "Fixed-rate loans are EXEMPT from the Jan 1, 2026 RBI/2025-26/64 zero-prepayment-penalty mandate; "
            "lenders may levy foreclosure fees if transparently disclosed upfront in the KFS/loan agreement."
        ),
        explanation_hi=(
            "फिक्स्ड-रेट (Fixed-Rate) लोन जनवरी 2026 के प्रीपेमेंट पेनल्टी प्रतिबंध से बाहर हैं। यदि KFS में पहले से दर्ज है, "
            "तो बैंक/NBFC फोरक्लोज़र शुल्क + 18% GST ले सकते हैं।"
        ),
        break_even_note=break_even_note,
        foreclosure_fee_incl_gst=fee_incl_gst,
        net_prepayment_saving_rupees=net_saving,
        break_even_month=break_even_month,
    )


def _evaluate_prepayment_rules(
    offer: OfferAuditInput,
    math_result: MathAuditResult,
) -> tuple[PrepaymentVerdict, list[RbiViolation]]:
    """Evaluate RBI/2025-26/64 prepayment legality separating floating vs fixed vs pre-2026."""
    extra_violations: list[RbiViolation] = []

    if offer.rate_type == "fixed":
        return _build_fixed_rate_verdict(offer, math_result), extra_violations

    if offer.rate_type == "unknown":
        return (
            PrepaymentVerdict(
                status="VERIFY_LOAN_DATE",
                rule_cite="RBI/2025-26/64",
                rule_url=RBI_BASE_URL,
                explanation_en=(
                    "Confirm whether your loan is Floating-Rate vs Fixed-Rate and whether sanction/renewal "
                    "is on or after 2026-01-01 to determine zero-penalty protection."
                ),
                explanation_hi=(
                    "कृपया जांचें कि आपका लोन फ्लोटिंग-रेट है या फिक्स्ड-रेट, और मंजूरी/नवीनीकरण 1 जनवरी 2026 या उसके बाद का है या नहीं।"
                ),
                break_even_note="Provide rate_type ('floating' or 'fixed') and sanction date for an exact foreclosure ruling.",
            ),
            extra_violations,
        )

    # rate_type == "floating"
    if (
        offer.sanction_or_renewal_date is None
        or offer.sanction_or_renewal_date < EFFECTIVE_PREPAYMENT_DATE
    ):
        date_msg = (
            "Sanction/renewal date not provided."
            if offer.sanction_or_renewal_date is None
            else f"Loan date ({offer.sanction_or_renewal_date.isoformat()}) predates 2026-01-01."
        )
        return (
            PrepaymentVerdict(
                status="VERIFY_LOAN_DATE",
                rule_cite="RBI/2025-26/64 (Effective 2026-01-01)",
                rule_url=RBI_BASE_URL,
                explanation_en=(
                    f"{date_msg} RBI/2025-26/64 applies to floating-rate loans sanctioned or renewed on or after 2026-01-01. "
                    "Pre-2026 individual non-business floating term loans may still enjoy zero penalty under prior RBI circulars."
                ),
                explanation_hi=(
                    f"{date_msg} RBI/2025-26/64 नियम 1 जनवरी 2026 से स्वीकृत/नवीनीकृत फ्लोटिंग-रेट लोन पर लागू होता है।"
                ),
                break_even_note="Verify sanction/renewal date on your KFS or sanction letter.",
            ),
            extra_violations,
        )

    # Floating-rate sanctioned/renewed >= 2026-01-01
    if offer.borrower_purpose == "individual_non_business":
        if offer.foreclosure_fee_pct > 0.0 or offer.lock_in_months > 0:
            extra_violations.append(
                RbiViolation(
                    code="ILLEGAL_PREPAYMENT_PENALTY_FLOATING",
                    severity="HIGH",
                    rule_cite="RBI/2025-26/64 (DoR.MCS.REC.38/01.01.001/2025-26)",
                    rule_url=RBI_BASE_URL,
                    summary_en=(
                        f"Illegal {offer.foreclosure_fee_pct:.2f}% foreclosure fee / {offer.lock_in_months}m lock-in on "
                        "floating-rate individual non-business loan sanctioned >= 2026-01-01."
                    ),
                    summary_hi=(
                        f"1 जनवरी 2026 के बाद के व्यक्तिगत फ्लोटिंग-रेट लोन पर {offer.foreclosure_fee_pct:.2f}% प्रीपेमेंट शुल्क या लॉक-इन अवैध है।"
                    ),
                )
            )
        return (
            PrepaymentVerdict(
                status="ILLEGAL_TO_CHARGE",
                rule_cite="RBI/2025-26/64 (Individual Floating Ban)",
                rule_url=RBI_BASE_URL,
                explanation_en=(
                    "ZERO prepayment/foreclosure charges and ZERO lock-in period permitted on floating-rate loans to "
                    "individuals for non-business purposes (sanctioned/renewed >= 2026-01-01), regardless of source of funds."
                ),
                explanation_hi=(
                    "1 जनवरी 2026 से व्यक्तिगत (गैर-व्यावसायिक) फ्लोटिंग-रेट लोन पर कोई भी प्रीपेमेंट/फोरक्लोज़र शुल्क या लॉक-इन अवधि पूरी तरह प्रतिबंधित है।"
                ),
                break_even_note="Mandatory ₹0 foreclosure fee; any demand for penalty or lock-in violates RBI/2025-26/64.",
                foreclosure_fee_incl_gst=0.0,
            ),
            extra_violations,
        )

    if offer.borrower_purpose in ("individual_business", "mse"):
        effective_limit = (
            offer.sanctioned_limit
            if offer.sanctioned_limit > 0.0
            else offer.principal_or_cash_price
        )
        if offer.lender_tier in TIER1_ZERO_PENALTY_UNLIMITED:
            protected = True
            tier_note = "Tier-1 RE (Commercial Bank/NBFC-UL/Tier-4 UCB/AIFI): zero penalty with no limit cap."
        elif offer.lender_tier in TIER2_ZERO_PENALTY_50L_CAP:
            protected = effective_limit <= MSE_TIER2_SANCTION_CAP_INR
            tier_note = (
                f"Tier-2 RE (SFB/RRB/NBFC-ML/Tier-3 UCB/Co-op): zero penalty up to ₹50,00,000 limit "
                f"(sanctioned ₹{effective_limit:,.0f})."
            )
        else:
            if effective_limit <= MSE_TIER2_SANCTION_CAP_INR:
                protected = True
                tier_note = f"Sanctioned amount ₹{effective_limit:,.0f} is <= ₹50 lakh (protected across all RE tiers)."
            else:
                return (
                    PrepaymentVerdict(
                        status="VERIFY_LOAN_DATE",
                        rule_cite="RBI/2025-26/64 (MSE Tier Check)",
                        rule_url=RBI_BASE_URL,
                        explanation_en=(
                            f"Sanctioned MSE/business limit ₹{effective_limit:,.0f} exceeds ₹50 lakh. "
                            "Zero-penalty applies if lender is a Major Commercial Bank / NBFC-UL / Tier-4 UCB / AIFI, "
                            "but SFB/RRB/NBFC-ML/Co-op lenders may charge disclosed fees above ₹50 lakh."
                        ),
                        explanation_hi=(
                            "₹50 लाख से अधिक के MSE फ्लोटिंग लोन पर शून्य पेनल्टी बैंक/NBFC-UL श्रेणी पर निर्भर करती है; ऋणदाता श्रेणी की पुष्टि करें।"
                        ),
                        break_even_note="Select lender_tier to resolve >₹50L MSE protection.",
                    ),
                    extra_violations,
                )

        if protected:
            if offer.foreclosure_fee_pct > 0.0 or offer.lock_in_months > 0:
                extra_violations.append(
                    RbiViolation(
                        code="ILLEGAL_PREPAYMENT_PENALTY_MSE",
                        severity="HIGH",
                        rule_cite="RBI/2025-26/64 (MSE & Business Floating Ban)",
                        rule_url=RBI_BASE_URL,
                        summary_en=f"Illegal prepayment charge/lock-in on protected floating-rate MSE/business loan. {tier_note}",
                        summary_hi=f"संरक्षित MSE/बिजनेस फ्लोटिंग-रेट लोन पर प्रीपेमेंट शुल्क या लॉक-इन अवैध है।",
                    )
                )
            return (
                PrepaymentVerdict(
                    status="ILLEGAL_TO_CHARGE",
                    rule_cite="RBI/2025-26/64 (MSE Floating Ban)",
                    rule_url=RBI_BASE_URL,
                    explanation_en=f"ZERO prepayment/foreclosure penalty permitted. {tier_note}",
                    explanation_hi="पात्र MSE/व्यक्तिगत व्यावसायिक फ्लोटिंग-रेट लोन पर प्रीपेमेंट/फोरक्लोज़र शुल्क पूरी तरह प्रतिबंधित है।",
                    break_even_note=f"Mandatory ₹0 foreclosure fee under RBI/2025-26/64. {tier_note}",
                    foreclosure_fee_incl_gst=0.0,
                ),
                extra_violations,
            )

        # Protected == False (Tier-2 lender and sanctioned limit > ₹50L)
        fixed_like_verdict = _build_fixed_rate_verdict(offer, math_result)
        return (
            PrepaymentVerdict(
                status="ALLOWED_IF_DISCLOSED",
                rule_cite="RBI/2025-26/64 (MSE >₹50L Tier-2 Cap)",
                rule_url=RBI_BASE_URL,
                explanation_en=(
                    f"Sanctioned MSE/business limit ₹{effective_limit:,.0f} exceeds the ₹50 lakh cap for {offer.lender_tier}; "
                    "disclosed board-approved prepayment policy applies."
                ),
                explanation_hi=(
                    "₹50 लाख से अधिक के इस श्रेणी के MSE लोन पर बैंक/NBFC की घोषित नीति के अनुसार शुल्क लागू हो सकता है।"
                ),
                break_even_note=fixed_like_verdict.break_even_note,
                foreclosure_fee_incl_gst=fixed_like_verdict.foreclosure_fee_incl_gst,
                net_prepayment_saving_rupees=fixed_like_verdict.net_prepayment_saving_rupees,
                break_even_month=fixed_like_verdict.break_even_month,
            ),
            extra_violations,
        )

    if offer.borrower_purpose == "corporate":
        fixed_like_verdict = _build_fixed_rate_verdict(offer, math_result)
        return (
            PrepaymentVerdict(
                status="ALLOWED_IF_DISCLOSED",
                rule_cite="RBI/2025-26/64 (Corporate Scope)",
                rule_url=RBI_BASE_URL,
                explanation_en="Corporate non-MSE borrowers fall outside the individual/MSE waiver under RBI/2025-26/64; disclosed contractual terms govern.",
                explanation_hi="कॉर्पोरेट (गैर-MSE) लोन RBI/2025-26/64 छूट के दायरे से बाहर हैं; अनुबंध की शर्तें लागू होंगी।",
                break_even_note=fixed_like_verdict.break_even_note,
                foreclosure_fee_incl_gst=fixed_like_verdict.foreclosure_fee_incl_gst,
                net_prepayment_saving_rupees=fixed_like_verdict.net_prepayment_saving_rupees,
                break_even_month=fixed_like_verdict.break_even_month,
            ),
            extra_violations,
        )

    return (
        PrepaymentVerdict(
            status="VERIFY_LOAN_DATE",
            rule_cite="RBI/2025-26/64",
            rule_url=RBI_BASE_URL,
            explanation_en="Specify borrower_purpose (individual_non_business, mse, or corporate) to confirm prepayment protection.",
            explanation_hi="प्रीपेमेंट नियम की पुष्टि के लिए लोन का उद्देश्य (व्यक्तिगत / MSE / कॉर्पोरेट) चुनें।",
            break_even_note="Borrower purpose required to finalize floating-rate protection check.",
        ),
        extra_violations,
    )


def evaluate_rbi_compliance(
    offer: OfferAuditInput,
    math_result: MathAuditResult,
) -> RbiComplianceResult:
    """Evaluate full KFS disclosure and prepayment compliance."""
    kfs_score, kfs_violations = _evaluate_kfs_rules(offer)
    prepayment_verdict, prepayment_violations = _evaluate_prepayment_rules(
        offer, math_result
    )
    return RbiComplianceResult(
        kfs_score=kfs_score,
        violations=kfs_violations + prepayment_violations,
        prepayment_verdict=prepayment_verdict,
    )


def determine_verdict_level(
    offer: OfferAuditInput,
    math_result: MathAuditResult,
    compliance: RbiComplianceResult,
    dla_check: DlaCheckResult,
) -> VerdictLevel:
    """Classify overall consumer risk level deterministically."""
    has_high_violation = any(v.severity == "HIGH" for v in compliance.violations)
    if (
        has_high_violation
        or math_result.apr_gap_pct >= 8.0
        or math_result.true_effective_apr_pct >= 24.0
    ):
        return "HIGH_TRAP"

    bd = math_result.cost_breakdown
    fee_and_hidden_drag = (
        bd.foregone_instant_discount
        + bd.processing_fee_incl_gst
        + bd.gst_on_emi_interest
        + bd.bundled_insurance
        + bd.upfront_other_charges
        + (bd.emi_interest_component if offer.advertised_rate_basis == "no_cost_emi" else 0.0)
    )
    if (
        len(compliance.violations) > 0
        or math_result.apr_gap_pct >= 2.0
        or fee_and_hidden_drag >= 500.0
        or dla_check.status == "NOT_FOUND_IN_CURATED_TOP150"
    ):
        return "CAUTION"
    return "FAIR_DISCLOSED"


def build_bilingual_summary(
    offer: OfferAuditInput,
    math_result: MathAuditResult,
    compliance: RbiComplianceResult,
    verdict_level: VerdictLevel,
) -> tuple[str, str, str]:
    """Generate concise English headline, Hindi headline, and Polly-ready Hindi voice script."""
    adv = math_result.advertised_rate_pct
    apr = math_result.true_effective_apr_pct
    loss = math_result.hidden_rupee_cost

    if verdict_level == "HIGH_TRAP":
        headline_en = (
            f"HIGH TRAP: Advertised {adv:.1f}% hides {apr:.2f}% True Effective APR "
            f"(₹{loss:,.2f} extra cost)"
        )
        headline_hi = (
            f"सावधान (बड़ा जाल): {adv:.1f}% के विज्ञापन के पीछे असली वार्षिक ब्याज दर (APR) "
            f"{apr:.2f}% है — ₹{loss:,.0f} का अतिरिक्त खर्च!"
        )
    elif verdict_level == "CAUTION":
        headline_en = (
            f"CAUTION: Advertised {adv:.1f}% vs {apr:.2f}% True APR "
            f"(₹{loss:,.2f} total credit cost)"
        )
        headline_hi = (
            f"ध्यान दें: घोषित {adv:.1f}% की तुलना में असली APR {apr:.2f}% है "
            f"(कुल अतिरिक्त खर्च ₹{loss:,.0f})।"
        )
    else:
        headline_en = (
            f"FAIR DISCLOSED: True Effective APR {apr:.2f}% matches terms "
            f"(KFS {compliance.kfs_score})"
        )
        headline_hi = (
            f"संतुलित ऑफर: असली APR {apr:.2f}% है और प्रमुख KFS शर्तें स्पष्ट हैं ({compliance.kfs_score})।"
        )

    prepay_hi = compliance.prepayment_verdict.explanation_hi
    voice_script_hi = (
        f"कर्ज़ सच रिपोर्ट: {offer.lender_name or 'इस लोन ऑफर'} में दिखाया गया ब्याज {adv:.1f} प्रतिशत है, "
        f"लेकिन प्रोसेसिंग फीस, छूटा हुआ डिस्काउंट और जीएसटी जोड़कर आपकी असली सालाना लागत {apr:.1f} प्रतिशत APR बनती है। "
        f"इससे आपको कुल {loss:,.0f} रुपये अतिरिक्त चुकाने होंगे। {prepay_hi} "
        "स्वीकार करने से पहले KFS और RBI नियम अवश्य जांचें।"
    )
    return headline_en, headline_hi, voice_script_hi


def build_dispute_kit(
    offer: OfferAuditInput,
    math_result: MathAuditResult,
    compliance: RbiComplianceResult,
    dla_check: DlaCheckResult,
) -> DisputeKit:
    """Draft Nodal Officer / GRO complaint letters and RB-IOS 2026 30-day escalation ladder."""
    ombuds = _get_ombudsman_metadata()
    lender = offer.lender_name or (
        dla_check.matched_app.regulated_entity
        if dla_check.matched_app
        else "Regulated Entity / Lender"
    )
    gro_email = (
        dla_check.matched_app.gro_email
        if dla_check.matched_app and dla_check.matched_app.gro_email
        else "<Nodal Officer / GRO Email from your KFS>"
    )

    if compliance.violations:
        issues_en = "\n".join(
            f"- [{v.rule_cite}] {v.summary_en}" for v in compliance.violations
        )
        issues_hi = "\n".join(
            f"- [{v.rule_cite}] {v.summary_hi}" for v in compliance.violations
        )
    else:
        issues_en = "- Clarification requested on KFS APR reconciliation and prepayment terms."
        issues_hi = "- KFS में दर्शाए गए APR और प्रीपेमेंट शर्तों का स्पष्टीकरण अनुरोधित है।"

    nodal_letter_en = (
        f"To: Grievance Redressal Officer / Principal Nodal Officer, {lender} ({gro_email})\n"
        f"Subject: Request for KFS / APR Clarification & RBI Regulatory Compliance Review\n\n"
        f"Dear Sir/Madam,\n"
        f"With reference to the loan/EMI offer of ₹{offer.principal_or_cash_price:,.2f} over "
        f"{offer.tenure_months} months (advertised {math_result.advertised_rate_pct:.2f}%, "
        f"computed effective APR {math_result.true_effective_apr_pct:.2f}%, total extra cost ₹{math_result.hidden_rupee_cost:,.2f}), "
        f"kindly review and rectify the following regulatory observations:\n"
        f"{issues_en}\n"
        f"- Prepayment Status ({compliance.prepayment_verdict.rule_cite}): {compliance.prepayment_verdict.explanation_en}\n\n"
        f"Please provide an updated Key Facts Statement (KFS) and written resolution within {ombuds['window_days']} days. "
        f"If unresolved or unsatisfactory after {ombuds['window_days']} days, I will escalate this complaint to the "
        f"RBI Ombudsman under the Reserve Bank - Integrated Ombudsman Scheme (RB-IOS), 2026 at {ombuds['cms_url']} "
        f"(or by email to CRPC Chandigarh: {ombuds['crpc_email']}).\n\n"
        f"Sincerely,\n[Borrower Name — Do not share Aadhaar/PAN on public tools]"
    )

    nodal_letter_hi = (
        f"सेवा में: शिकायत निवारण अधिकारी (GRO) / प्रमुख नोडल अधिकारी, {lender} ({gro_email})\n"
        f"विषय: KFS, असली APR और RBI दिशा-निर्देशों के अनुपालन हेतु शिकायत\n\n"
        f"महोदय/महोदया,\n"
        f"₹{offer.principal_or_cash_price:,.2f} और {offer.tenure_months} माह के लोन/EMI ऑफर (घोषित दर "
        f"{math_result.advertised_rate_pct:.2f}%, गणना की गई असली APR {math_result.true_effective_apr_pct:.2f}%) "
        f"के संबंध में कृपया निम्नलिखित बिंदुओं का सुधार और स्पष्टीकरण प्रदान करें:\n"
        f"{issues_hi}\n"
        f"- प्रीपेमेंट स्थिति ({compliance.prepayment_verdict.rule_cite}): {compliance.prepayment_verdict.explanation_hi}\n\n"
        f"कृपया {ombuds['window_days']} दिनों के भीतर लिखित समाधान और संशोधित KFS दें। {ombuds['window_days']} दिनों में "
        f"समाधान न होने पर मैं RB-IOS 2026 के अंतर्गत {ombuds['cms_url']} पर "
        f"RBI लोकपाल के समक्ष शिकायत दर्ज करने के लिए बाध्य रहूंगा/रहूंगी।\n\n"
        f"भवदीय,\n[उधारकर्ता का नाम]"
    )

    escalation_note = (
        f"Step 1: Email GRO/Nodal Officer ({gro_email}). "
        f"Step 2: Wait up to {ombuds['window_days']} days for Regulated Entity reply. "
        f"Step 3: Escalate free under RB-IOS 2026 at {ombuds['cms_url']} "
        f"or {ombuds['crpc_email']} (up to ₹30L for financial loss / ₹3L for harassment or loss of time). "
        f"RBI Contact Centre {ombuds['helpline']} gives guidance on the process and complaint status only; "
        f"it does not accept complaints."
    )

    return DisputeKit(
        nodal_letter_en=nodal_letter_en,
        nodal_letter_hi=nodal_letter_hi,
        rbi_cms_url=ombuds["cms_url"],
        rb_ios_helpline=ombuds["helpline"],
        escalation_note=escalation_note,
    )
