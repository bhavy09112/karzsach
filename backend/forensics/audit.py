"""Top-level pure forensic audit orchestrator combining math, RBI rules, and DLA lookup."""

from __future__ import annotations

import uuid

from .dla_lookup import check_lender_dla
from .models import FullAuditResponse, OfferAuditInput
from .rbi_rules import (
    build_bilingual_summary,
    build_dispute_kit,
    determine_verdict_level,
    evaluate_rbi_compliance,
)
from .xirr_apr import calculate_offer_math

DISCLAIMER_EN = (
    "KarzSach is an educational cashflow & RBI disclosure screening aid, not licensed financial or legal advice. "
    "Verify final figures against your signed KFS/sanction letter and official RBI circulars."
)
DISCLAIMER_HI = (
    "कर्ज़ सच केवल एक शैक्षिक कैशफ्लो और RBI नियम जांच सहायता उपकरण है, न कि लाइसेंस प्राप्त वित्तीय या कानूनी सलाह। "
    "अंतिम निर्णय के लिए अपना हस्ताक्षरित KFS और आधिकारिक RBI परिपत्र अवश्य देखें।"
)


def run_full_audit(
    offer: OfferAuditInput,
    audit_id: str | None = None,
) -> FullAuditResponse:
    """Execute complete deterministic forensic audit across math, RBI compliance, and DLA registry."""
    resolved_id = audit_id or f"ks-{uuid.uuid4().hex[:10]}"
    math_result = calculate_offer_math(offer)
    compliance = evaluate_rbi_compliance(offer, math_result)
    dla_check = check_lender_dla(offer.lender_name)
    verdict_level = determine_verdict_level(offer, math_result, compliance, dla_check)
    headline_en, headline_hi, voice_script_hi = build_bilingual_summary(
        offer, math_result, compliance, verdict_level
    )
    dispute_kit = build_dispute_kit(offer, math_result, compliance, dla_check)

    return FullAuditResponse(
        audit_id=resolved_id,
        verdict_level=verdict_level,
        headline_en=headline_en,
        headline_hi=headline_hi,
        disclaimer_en=DISCLAIMER_EN,
        disclaimer_hi=DISCLAIMER_HI,
        math=math_result,
        rbi_compliance=compliance,
        dla_check=dla_check,
        voice_script_hi=voice_script_hi,
        dispute_kit=dispute_kit,
    )
