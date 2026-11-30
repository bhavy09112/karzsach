"""K-anonymized Bharat APR Fairness Index aggregation (n >= 5, demo_flag excluded)."""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Sequence
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from statistics import median

from .models import FairnessAuditRecord, FairnessCell, FairnessSummary

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
EMPIRICAL_OFFERS_PATH = DATA_DIR / "empirical_offers.json"
DEFAULT_MIN_CELL_SIZE = 5


@lru_cache(maxsize=1)
def load_empirical_store() -> tuple[list[FairnessAuditRecord], int]:
    """Load real anonymized user audit records and verified public benchmark count."""
    with EMPIRICAL_OFFERS_PATH.open("r", encoding="utf-8") as handle:
        raw: dict[str, object] = json.load(handle)

    raw_audits = raw.get("real_user_audits")
    records: list[FairnessAuditRecord] = []
    if isinstance(raw_audits, list):
        for item in raw_audits:
            if isinstance(item, dict):
                records.append(FairnessAuditRecord.model_validate(item))

    raw_public = raw.get("verified_public_examples")
    public_count = len(raw_public) if isinstance(raw_public, list) else 0
    return records, public_count


def aggregate_fairness_index(
    records: Sequence[FairnessAuditRecord] | None = None,
    min_cell_size: int = DEFAULT_MIN_CELL_SIZE,
) -> FairnessSummary:
    """Aggregate real non-demo audits by (category, lender_tier) with n >= 5 suppression."""
    stored_records, verified_public_count = load_empirical_store()
    source_records = stored_records if records is None else records

    real_records: list[FairnessAuditRecord] = []
    excluded_demo = 0
    for rec in source_records:
        if rec.demo_flag:
            excluded_demo += 1
        else:
            real_records.append(rec)

    grouped: dict[tuple[str, str], list[FairnessAuditRecord]] = defaultdict(list)
    for rec in real_records:
        grouped[(rec.category, rec.lender_tier)].append(rec)

    cells: list[FairnessCell] = []
    suppressed_count = 0

    for (category, lender_tier), group in sorted(grouped.items()):
        n = len(group)
        if n < min_cell_size:
            suppressed_count += 1
            cells.append(
                FairnessCell(
                    category=category,
                    lender_tier=lender_tier,
                    sample_count=n,
                    suppressed=True,
                )
            )
            continue

        avg_adv = sum(r.advertised_rate_pct for r in group) / n
        avg_apr = sum(r.true_effective_apr_pct for r in group) / n
        avg_gap = sum(r.apr_gap_pct for r in group) / n
        med_loss = median(r.hidden_rupee_cost for r in group)
        viol_rate = (sum(1 for r in group if r.has_kfs_violation) / n) * 100.0

        cells.append(
            FairnessCell(
                category=category,
                lender_tier=lender_tier,
                sample_count=n,
                suppressed=False,
                avg_advertised_rate_pct=round(avg_adv, 2),
                avg_true_apr_pct=round(avg_apr, 2),
                avg_apr_gap_pct=round(avg_gap, 2),
                median_hidden_cost_rupees=round(float(med_loss), 2),
                kfs_violation_rate_pct=round(viol_rate, 2),
            )
        )

    return FairnessSummary(
        total_real_audits=len(real_records),
        excluded_demo_audits=excluded_demo,
        min_cell_size_k_anonymity=min_cell_size,
        cells=cells,
        suppressed_cells_count=suppressed_count,
        verified_public_examples_count=verified_public_count,
        generated_at=datetime.now(timezone.utc).isoformat(),
        methodology_note=(
            f"Only demo_flag=false records are aggregated; cells with sample_count < {min_cell_size} "
            "are suppressed for k-anonymity privacy."
        ),
    )
