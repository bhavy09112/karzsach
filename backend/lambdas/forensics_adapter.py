"""Clean adapter bridging AWS Lambdas and FastAPI server directly to backend/forensics/."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence

from pydantic import ValidationError

from forensics import (
    DlaEntry,
    FairnessAuditRecord,
    OcrFieldOverrides,
    OfferAuditInput,
    aggregate_fairness_index,
    audit_screenshot_text,
    load_dla_registry,
    load_empirical_store,
    run_full_audit,
    search_dla_entries,
)
from lambdas.common import RBI_DLA_PORTAL_URL, ApiDomainError
from lambdas.schemas import format_pydantic_details

_OFFER_INPUT_KEYS = set(OfferAuditInput.model_fields.keys())
_OVERRIDE_KEYS = set(OcrFieldOverrides.model_fields.keys())
_DLA_ENTRY_KEYS = set(DlaEntry.model_fields.keys())


def execute_full_audit(offer_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Validate OfferAuditInput and run Agent 1's pure deterministic forensics engine."""
    filtered = {k: v for k, v in offer_dict.items() if k in _OFFER_INPUT_KEYS}
    try:
        offer = OfferAuditInput.model_validate(filtered)
    except ValidationError as exc:
        raise ApiDomainError(
            422,
            "VALIDATION_ERROR",
            "Offer failed forensic domain validation.",
            details=format_pydantic_details(exc),
        ) from exc

    result = run_full_audit(offer)
    return result.model_dump()


def parse_and_validate_ocr_text(
    raw_text: str,
    overrides: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Run Agent 1's OCR regex parser + numeric conservation gate + full audit."""
    clean_overrides: Optional[OcrFieldOverrides] = None
    if overrides:
        filtered_ov = {k: v for k, v in overrides.items() if k in _OVERRIDE_KEYS}
        if filtered_ov:
            try:
                clean_overrides = OcrFieldOverrides.model_validate(filtered_ov)
            except ValidationError as exc:
                raise ApiDomainError(
                    422,
                    "VALIDATION_ERROR",
                    "Invalid OCR override values.",
                    details=format_pydantic_details(exc),
                ) from exc

    ocr_res = audit_screenshot_text(raw_text or "", overrides=clean_overrides)
    return ocr_res.model_dump()


def _ddb_items_to_entries(ddb_items: List[Dict[str, Any]]) -> List[DlaEntry]:
    """Convert DynamoDB DLA records to validated DlaEntry objects, stripping internal index keys."""
    parsed: List[DlaEntry] = []
    for raw in ddb_items:
        filtered = {k: v for k, v in raw.items() if k in _DLA_ENTRY_KEYS}
        try:
            parsed.append(DlaEntry.model_validate(filtered))
        except ValidationError:
            continue
    return parsed


def search_dla_registry(
    query: str,
    limit: int = 10,
    ddb_items: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Search curated verified RBI DLA entries via forensics.dla_lookup (or DynamoDB items)."""
    if ddb_items:
        ddb_entries = _ddb_items_to_entries(ddb_items)
        entries = search_dla_entries(query, limit=limit, entries=ddb_entries)
        total_curated = len(ddb_entries)
    else:
        entries = search_dla_entries(query, limit=limit)
        total_curated = len(load_dla_registry())
    matches = [entry.model_dump() for entry in entries]

    return {
        "query": query,
        "total_matches": len(matches),
        "curated_registry_size": total_curated,
        "registry_note": (
            "Curated subset of verified RBI Citizen's Corner Digital Lending Apps. "
            "Absence from this subset is NOT proof of illegality; always verify directly on RBI's portal."
        ),
        "rbi_direct_check_url": RBI_DLA_PORTAL_URL,
        "matches": matches,
    }


def compute_fairness_index(
    stored_records: Sequence[Mapping[str, Any]],
    include_empirical: bool = True,
    min_cell_size: int = 5,
) -> Dict[str, Any]:
    """Aggregate Bharat APR Fairness Index via forensics.fairness_index enforcing n >= 5."""
    min_n = max(5, int(min_cell_size))
    empirical_records, _ = load_empirical_store()
    combined_records: List[FairnessAuditRecord] = list(empirical_records) if include_empirical else []

    for row in stored_records:
        kfs_viol = row.get("has_kfs_violation")
        if kfs_viol is None:
            kfs_viol = int(row.get("kfs_violation_count", 0) or 0) > 0
        combined_records.append(
            FairnessAuditRecord(
                category=str(row.get("category") or "other"),
                lender_tier=str(row.get("lender_tier") or "unknown"),  # type: ignore[arg-type]
                advertised_rate_pct=float(row.get("advertised_rate_pct", 0.0) or 0.0),
                true_effective_apr_pct=float(row.get("true_effective_apr_pct", 0.0) or 0.0),
                apr_gap_pct=float(row.get("apr_gap_pct", 0.0) or 0.0),
                hidden_rupee_cost=float(row.get("hidden_rupee_cost", 0.0) or 0.0),
                has_kfs_violation=bool(kfs_viol),
                demo_flag=bool(row.get("demo_flag", False)),
            )
        )

    summary = aggregate_fairness_index(records=combined_records, min_cell_size=min_n)
    return summary.model_dump()
