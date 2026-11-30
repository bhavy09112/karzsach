"""Shared Pydantic v2 request schemas aligning Lambda handlers and FastAPI local server with docs/openapi.yaml."""

from __future__ import annotations

import re
from typing import Any, Dict, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from lambdas.common import MAX_SCREENSHOT_BYTES, ApiDomainError

FILENAME_RE = re.compile(r"^[A-Za-z0-9._-]{1,120}\.(png|jpe?g|webp)$", re.IGNORECASE)
ROOM_ID_RE = re.compile(r"^[A-Za-z0-9]{6,12}$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class UploadUrlRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    filename: str = Field(..., min_length=1, max_length=128)
    content_type: Literal["image/png", "image/jpeg", "image/webp"]
    content_length: Optional[int] = Field(default=None, ge=1)

    @field_validator("filename")
    @classmethod
    def validate_filename(cls, value: str) -> str:
        cleaned = value.strip()
        if not FILENAME_RE.fullmatch(cleaned) or ".." in cleaned:
            raise ValueError("filename must be a safe .png, .jpg, .jpeg, or .webp name")
        return cleaned


class ScreenshotOverrides(BaseModel):
    model_config = ConfigDict(extra="ignore")

    cash_price: Optional[float] = Field(default=None, gt=0, le=100_000_000)
    instant_discount_lost: Optional[float] = Field(default=None, ge=0, le=100_000_000)
    emi_amount: Optional[float] = Field(default=None, gt=0, le=100_000_000)
    tenure_months: Optional[int] = Field(default=None, ge=1, le=600)
    processing_fee: Optional[float] = Field(default=None, ge=0, le=10_000_000)
    fee_gst_pct: Optional[float] = Field(default=None, ge=0, le=50)
    emi_interest_gst_pct: Optional[float] = Field(default=None, ge=0, le=50)
    advertised_rate_pct: Optional[float] = Field(default=None, ge=0, le=500)
    advertised_rate_basis: Optional[
        Literal["no_cost_emi", "flat_monthly", "flat_annual", "reducing_annual"]
    ] = None
    bundled_insurance: Optional[float] = Field(default=None, ge=0, le=10_000_000)
    lender_name: Optional[str] = Field(default=None, max_length=160)
    category: Optional[str] = Field(default=None, max_length=64)


class ScreenshotAuditRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    object_key: Optional[str] = Field(default=None, max_length=256)
    raw_ocr_text: Optional[str] = Field(default=None, max_length=10_000)
    overrides: Optional[ScreenshotOverrides] = None
    store_anonymized: bool = False
    demo_flag: bool = False

    @model_validator(mode="after")
    def require_source(self) -> "ScreenshotAuditRequest":
        has_key = bool(self.object_key and self.object_key.strip())
        has_text = bool(self.raw_ocr_text and self.raw_ocr_text.strip())
        if not has_key and not has_text:
            raise ValueError("Either object_key or raw_ocr_text must be provided.")
        return self


class KfsFlagsInput(BaseModel):
    model_config = ConfigDict(extra="ignore")

    apr_disclosed: bool = True
    amortization_schedule_present: bool = True
    cooling_off_days: int = Field(default=3, ge=0, le=365)
    kfs_validity_working_days: int = Field(default=3, ge=0, le=365)
    non_compounding_penal_charges: bool = True
    gro_contact_present: bool = True
    prepayment_clause_disclosed: bool = True
    unlisted_fee_claimed: bool = False
    is_credit_card_emi: bool = False
    loan_tenor_days: Optional[int] = Field(default=None, ge=1, le=36500)


class OfferAuditRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    audit_mode: Literal[
        "no_cost_emi",
        "personal_loan",
        "kfs_pdf",
        "flat_rate_check",
        "foreclosure_check",
    ]
    lender_name: str = Field(..., min_length=1, max_length=160)
    lender_tier: Literal[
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
    ] = "unknown"
    borrower_purpose: Literal[
        "individual_non_business",
        "individual_business",
        "mse",
        "corporate",
        "unknown",
    ] = "individual_non_business"
    rate_type: Literal["floating", "fixed", "unknown"] = "unknown"
    sanction_or_renewal_date: Optional[str] = Field(default=None)
    sanctioned_limit: float = Field(default=0.0, ge=0.0, le=1_000_000_000)
    principal_or_cash_price: float = Field(..., gt=0, le=100_000_000)
    instant_discount_lost: float = Field(default=0.0, ge=0, le=100_000_000)
    processing_fee: float = Field(default=0.0, ge=0, le=10_000_000)
    fee_gst_pct: float = Field(default=18.0, ge=0, le=50)
    bundled_insurance: float = Field(default=0.0, ge=0, le=10_000_000)
    upfront_other_charges: float = Field(default=0.0, ge=0, le=10_000_000)
    tenure_months: int = Field(..., ge=1, le=600)
    emi_amount: float = Field(default=0.0, ge=0, le=100_000_000)
    advertised_rate_pct: float = Field(default=0.0, ge=0, le=500)
    advertised_rate_basis: Literal[
        "no_cost_emi",
        "flat_monthly",
        "flat_annual",
        "reducing_annual",
    ] = "no_cost_emi"
    emi_interest_gst_pct: float = Field(default=18.0, ge=0, le=50)
    bank_subvention_interest_rate_pct: Optional[float] = Field(default=None, ge=0, le=100)
    remaining_principal: float = Field(default=0.0, ge=0, le=100_000_000)
    foreclosure_fee_pct: float = Field(default=0.0, ge=0, le=50)
    lock_in_months: int = Field(default=0, ge=0, le=120)
    kfs_flags: KfsFlagsInput = Field(default_factory=KfsFlagsInput)
    store_anonymized: bool = True
    demo_flag: bool = False
    category: str = Field(default="ecommerce_nce", min_length=1, max_length=64)

    @field_validator("sanction_or_renewal_date")
    @classmethod
    def validate_sanction_date(cls, value: Optional[str]) -> Optional[str]:
        if value is None or value == "":
            return None
        if not ISO_DATE_RE.fullmatch(value.strip()):
            raise ValueError("sanction_or_renewal_date must match YYYY-MM-DD")
        return value.strip()


class CoBuyerCreateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    audit_id: str = Field(..., min_length=3, max_length=64)
    sender_label: str = Field(..., min_length=1, max_length=40)
    summary: Dict[str, Any] = Field(default_factory=dict)


class CoBuyerRespondRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    decision: Literal["PAUSE_WAIT", "PROCEED_CAREFUL", "REJECT_TRAP"]
    note: str = Field(default="", max_length=400)
    responder_label: str = Field(default="Co-Buyer", min_length=1, max_length=40)


class CoolingOffRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    audit_id: str = Field(..., min_length=3, max_length=64)
    lender_name: str = Field(..., min_length=1, max_length=120)
    disbursed_at: str = Field(..., min_length=10, max_length=40)
    cooling_off_days: int = Field(..., ge=1, le=60)
    email: Optional[str] = Field(default=None, max_length=120)

    @field_validator("disbursed_at")
    @classmethod
    def validate_disbursed_at(cls, value: str) -> str:
        cleaned = value.strip()
        if not re.match(r"^\d{4}-\d{2}-\d{2}(T.*)?$", cleaned):
            raise ValueError("disbursed_at must be ISO date YYYY-MM-DD or ISO-8601 datetime")
        return cleaned

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: Optional[str]) -> Optional[str]:
        if value is None or value.strip() == "":
            return None
        cleaned = value.strip()
        if not EMAIL_RE.fullmatch(cleaned):
            raise ValueError("email must be a valid email address")
        return cleaned


class TtsRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    text: Optional[str] = Field(default=None, max_length=500)
    clip: Optional[Literal["trap_summary", "prepayment_illegal", "dla_unlisted", "cooling_off"]] = None


def validate_upload_size(content_length: Optional[int]) -> None:
    """Enforce 5 MB screenshot limit with 413 PAYLOAD_TOO_LARGE."""
    if content_length is not None and content_length > MAX_SCREENSHOT_BYTES:
        raise ApiDomainError(
            413,
            "PAYLOAD_TOO_LARGE",
            f"Declared upload exceeds maximum allowed {MAX_SCREENSHOT_BYTES} bytes.",
            details=[{"field": "content_length", "issue": f"max_bytes_{MAX_SCREENSHOT_BYTES}"}],
        )


def validate_room_id(room_id: str) -> str:
    cleaned = (room_id or "").strip()
    if not ROOM_ID_RE.fullmatch(cleaned):
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "room_id must be a 6-12 character alphanumeric code.",
            details=[{"field": "room_id", "issue": "invalid_room_id_format"}],
        )
    return cleaned.upper()


def format_pydantic_details(exc: Any) -> list[dict[str, str]]:
    """Convert Pydantic ValidationError into concise contract-compliant detail items."""
    details = []
    if hasattr(exc, "errors"):
        for err in exc.errors():
            loc = ".".join(str(part) for part in err.get("loc", ()) if part != "body")
            details.append({"field": loc or "body", "issue": str(err.get("msg", "invalid value"))})
    return details
