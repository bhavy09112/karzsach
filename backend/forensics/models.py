"""Strict Pydantic v2 domain models for KarzSach v2 financial forensics."""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

AuditMode = Literal[
    "no_cost_emi",
    "personal_loan",
    "kfs_pdf",
    "flat_rate_check",
    "foreclosure_check",
]

LenderTier = Literal[
    "major_commercial_bank",
    "nbfc_ul",
    "sfb",
    "rrb",
    "nbfc_ml",
    "coop_bank",
    "aifi",
    "tier4_ucb",
    "tier3_ucb",
    "unknown",
]

BorrowerPurpose = Literal[
    "individual_non_business",
    "individual_business",
    "mse",
    "corporate",
    "unknown",
]

RateType = Literal["floating", "fixed", "unknown"]

AdvertisedRateBasis = Literal[
    "no_cost_emi",
    "flat_monthly",
    "flat_annual",
    "reducing_annual",
]

VerdictLevel = Literal["HIGH_TRAP", "CAUTION", "FAIR_DISCLOSED"]
ViolationSeverity = Literal["HIGH", "WARN"]
PrepaymentStatus = Literal[
    "ILLEGAL_TO_CHARGE",
    "ALLOWED_IF_DISCLOSED",
    "VERIFY_LOAN_DATE",
]
DlaStatus = Literal[
    "VERIFIED_IN_CURATED_RBI_LIST",
    "NOT_FOUND_IN_CURATED_TOP150",
]
OcrStatus = Literal["CONSERVATION_OK", "NEEDS_CONFIRM"]


class KfsFlags(BaseModel):
    """Mandatory disclosure checklist under RBI/2024-25/18 and RBI/2025-26/36."""

    model_config = ConfigDict(extra="forbid")

    apr_disclosed: bool = True
    amortization_schedule_present: bool = True
    cooling_off_days: int = Field(default=3, ge=0, le=365)
    kfs_validity_working_days: int = Field(default=3, ge=0, le=365)
    non_compounding_penal_charges: bool = True
    gro_contact_present: bool = True
    prepayment_clause_disclosed: bool = True
    unlisted_fee_claimed: bool = False
    is_credit_card_emi: bool = False
    loan_tenor_days: int | None = Field(default=None, ge=1, le=36500)


class OfferAuditInput(BaseModel):
    """Structured loan, EMI, or KFS offer input for deterministic forensic audit."""

    model_config = ConfigDict(extra="forbid")

    audit_mode: AuditMode = "no_cost_emi"
    lender_name: str = Field(default="", max_length=160)
    lender_tier: LenderTier = "unknown"
    borrower_purpose: BorrowerPurpose = "individual_non_business"
    rate_type: RateType = "unknown"
    sanction_or_renewal_date: date | None = None
    sanctioned_limit: float = Field(default=0.0, ge=0.0)

    principal_or_cash_price: float = Field(..., gt=0.0)
    instant_discount_lost: float = Field(default=0.0, ge=0.0)
    processing_fee: float = Field(default=0.0, ge=0.0)
    fee_gst_pct: float = Field(default=18.0, ge=0.0, le=50.0)
    bundled_insurance: float = Field(default=0.0, ge=0.0)
    upfront_other_charges: float = Field(default=0.0, ge=0.0)

    tenure_months: int = Field(..., ge=1, le=600)
    emi_amount: float = Field(default=0.0, ge=0.0)
    advertised_rate_pct: float = Field(default=0.0, ge=0.0, le=500.0)
    advertised_rate_basis: AdvertisedRateBasis = "no_cost_emi"
    emi_interest_gst_pct: float = Field(default=18.0, ge=0.0, le=50.0)
    bank_subvention_interest_rate_pct: float | None = Field(
        default=None, ge=0.0, le=100.0
    )

    remaining_principal: float = Field(default=0.0, ge=0.0)
    foreclosure_fee_pct: float = Field(default=0.0, ge=0.0, le=50.0)
    lock_in_months: int = Field(default=0, ge=0, le=120)

    kfs_flags: KfsFlags = Field(default_factory=KfsFlags)
    store_anonymized: bool = True
    demo_flag: bool = False
    category: str = Field(default="ecommerce_nce", min_length=1, max_length=64)

    @model_validator(mode="after")
    def validate_cash_alternative_positive(self) -> OfferAuditInput:
        """Ensure net cash value remains strictly positive after discount/fees."""
        upfront_fees = (
            self.processing_fee * (1.0 + self.fee_gst_pct / 100.0)
            + self.bundled_insurance
            + self.upfront_other_charges
        )
        net_effective = (
            self.principal_or_cash_price - self.instant_discount_lost - upfront_fees
        )
        if net_effective <= 0.0:
            raise ValueError(
                "Effective net disbursed amount must exceed 0 after lost discount and upfront charges."
            )
        if self.emi_amount <= 0.0 and self.advertised_rate_basis == "no_cost_emi":
            if self.audit_mode != "foreclosure_check" and self.remaining_principal <= 0.0:
                raise ValueError(
                    "emi_amount must be > 0 for no_cost_emi/personal_loan unless computing from flat/reducing rate."
                )
        return self


class MonthlyInstallmentBreakdown(BaseModel):
    """Per-month reducing-balance EMI amortization and GST slice."""

    model_config = ConfigDict(extra="forbid")

    month: int = Field(..., ge=1)
    opening_principal: float
    emi_base: float
    interest_component: float
    principal_component: float
    gst_on_interest: float
    total_monthly_outflow: float
    closing_principal: float


class CostBreakdown(BaseModel):
    """Itemized rupee breakdown of hidden credit costs."""

    model_config = ConfigDict(extra="forbid")

    foregone_instant_discount: float
    processing_fee_incl_gst: float
    # Interest embedded in the EMI stream. In a merchant-subvented "No-Cost EMI" the EMIs
    # sum to the listed price, so this interest is already inside the price and is
    # INFORMATIONAL: do not add it to the hidden cost. See emi_excess_over_price.
    emi_interest_component: float
    gst_on_emi_interest: float
    bundled_insurance: float
    upfront_other_charges: float
    # Additive line: rupees the EMIs add ABOVE the listed price (0 for a true No-Cost EMI;
    # positive when the borrower pays interest on top). Identity (to within Rs 1):
    # hidden_rupee_cost = foregone_instant_discount + processing_fee_incl_gst
    #   + emi_excess_over_price + gst_on_emi_interest + bundled_insurance + upfront_other_charges
    emi_excess_over_price: float = 0.0


class MathAuditResult(BaseModel):
    """Deterministic XIRR/APR and rupee cost output."""

    model_config = ConfigDict(extra="forbid")

    net_disbursed_effective: float
    total_paid_with_gst: float
    advertised_rate_pct: float
    advertised_annual_rate_pct: float
    true_effective_apr_pct: float
    nominal_reducing_apr_pct: float
    apr_gap_pct: float
    hidden_rupee_cost: float
    cost_breakdown: CostBreakdown
    schedule: list[MonthlyInstallmentBreakdown] = Field(default_factory=list)


class RbiViolation(BaseModel):
    """Individual RBI regulatory disclosure or charge violation."""

    model_config = ConfigDict(extra="forbid")

    code: str
    severity: ViolationSeverity
    rule_cite: str
    rule_url: str
    summary_en: str
    summary_hi: str


class PrepaymentVerdict(BaseModel):
    """Prepayment/foreclosure legality and break-even verdict under RBI/2025-26/64."""

    model_config = ConfigDict(extra="forbid")

    status: PrepaymentStatus
    rule_cite: str
    rule_url: str
    explanation_en: str
    explanation_hi: str
    break_even_note: str
    foreclosure_fee_incl_gst: float = 0.0
    net_prepayment_saving_rupees: float | None = None
    break_even_month: int | None = None


class RbiComplianceResult(BaseModel):
    """Aggregate KFS compliance and prepayment audit result."""

    model_config = ConfigDict(extra="forbid")

    kfs_score: str
    violations: list[RbiViolation]
    prepayment_verdict: PrepaymentVerdict


class DlaEntry(BaseModel):
    """Verified Digital Lending App / Regulated Entity record."""

    model_config = ConfigDict(extra="forbid")

    app_id: str
    app_name: str
    aliases: list[str] = Field(default_factory=list)
    regulated_entity: str
    re_category: str
    lsp_name: str
    gro_name: str = ""
    gro_email: str = ""
    gro_phone: str = ""
    official_url: str
    source: str
    verified_on: str
    contact_note: str = ""


class DlaCheckResult(BaseModel):
    """Verification outcome against curated RBI DLA dataset."""

    model_config = ConfigDict(extra="forbid")

    status: DlaStatus
    match_score: float = Field(default=0.0, ge=0.0, le=1.0)
    matched_app: DlaEntry | None = None
    rbi_direct_check_url: str = (
        "https://www.rbi.org.in/commonman/English/Scripts/DigitalLendingApps.aspx"
    )
    warning_en: str = ""
    warning_hi: str = ""


class DisputeKit(BaseModel):
    """Actionable grievance draft and RB-IOS 2026 escalation ladder."""

    model_config = ConfigDict(extra="forbid")

    nodal_letter_en: str
    nodal_letter_hi: str
    rbi_cms_url: str = "https://cms.rbi.org.in"
    rb_ios_helpline: str = "14448"
    escalation_note: str


class FullAuditResponse(BaseModel):
    """Complete deterministic forensic audit response matching API contract."""

    model_config = ConfigDict(extra="forbid")

    audit_id: str
    verdict_level: VerdictLevel
    headline_en: str
    headline_hi: str
    disclaimer_en: str
    disclaimer_hi: str
    math: MathAuditResult
    rbi_compliance: RbiComplianceResult
    dla_check: DlaCheckResult
    voice_script_hi: str
    dispute_kit: DisputeKit


class ExtractedOfferFields(BaseModel):
    """Numeric and lender attributes extracted from raw mobile screenshot OCR text."""

    model_config = ConfigDict(extra="forbid")

    cash_price: float | None = Field(default=None, gt=0.0)
    instant_discount_lost: float = Field(default=0.0, ge=0.0)
    emi_amount: float | None = Field(default=None, gt=0.0)
    tenure_months: int | None = Field(default=None, ge=1, le=600)
    processing_fee: float = Field(default=0.0, ge=0.0)
    fee_gst_pct: float = Field(default=18.0, ge=0.0, le=50.0)
    emi_interest_gst_pct: float = Field(default=18.0, ge=0.0, le=50.0)
    advertised_rate_pct: float = Field(default=0.0, ge=0.0, le=500.0)
    advertised_rate_basis: AdvertisedRateBasis = "no_cost_emi"
    bundled_insurance: float = Field(default=0.0, ge=0.0)
    lender_name: str = ""


class OcrFieldOverrides(BaseModel):
    """User-confirmed numeric chip overrides for OCR conservation re-evaluation."""

    model_config = ConfigDict(extra="forbid")

    cash_price: float | None = None
    instant_discount_lost: float | None = None
    emi_amount: float | None = None
    tenure_months: int | None = None
    processing_fee: float | None = None
    fee_gst_pct: float | None = None
    emi_interest_gst_pct: float | None = None
    advertised_rate_pct: float | None = None
    advertised_rate_basis: AdvertisedRateBasis | None = None
    bundled_insurance: float | None = None
    lender_name: str | None = None


class OcrConservationResult(BaseModel):
    """Numeric conservation sanity check outcome for screenshot OCR."""

    model_config = ConfigDict(extra="forbid")

    ocr_status: OcrStatus
    confidence: float = Field(..., ge=0.0, le=1.0)
    extracted: ExtractedOfferFields
    suspicious_fields: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    implied_apr_pct: float | None = None
    total_outflow: float | None = None
    net_principal: float | None = None
    conservation_passed: bool
    audit: FullAuditResponse | None = None


class FairnessAuditRecord(BaseModel):
    """Anonymized audit observation record for Fairness Index aggregation."""

    model_config = ConfigDict(extra="forbid")

    category: str
    lender_tier: LenderTier
    advertised_rate_pct: float
    true_effective_apr_pct: float
    apr_gap_pct: float
    hidden_rupee_cost: float
    has_kfs_violation: bool = False
    demo_flag: bool = False


class FairnessCell(BaseModel):
    """K-anonymized aggregate cell for KarzSach Bharat APR Fairness Index."""

    model_config = ConfigDict(extra="forbid")

    category: str
    lender_tier: str
    sample_count: int = Field(..., ge=0)
    suppressed: bool
    avg_advertised_rate_pct: float | None = None
    avg_true_apr_pct: float | None = None
    avg_apr_gap_pct: float | None = None
    median_hidden_cost_rupees: float | None = None
    kfs_violation_rate_pct: float | None = None


class FairnessSummary(BaseModel):
    """Summary payload for GET /index enforcing n >= 5 k-anonymity."""

    model_config = ConfigDict(extra="forbid")

    total_real_audits: int = Field(..., ge=0)
    excluded_demo_audits: int = Field(..., ge=0)
    min_cell_size_k_anonymity: int = Field(default=5, ge=1)
    cells: list[FairnessCell]
    suppressed_cells_count: int = Field(..., ge=0)
    verified_public_examples_count: int = Field(..., ge=0)
    generated_at: str
    methodology_note: str
