"""Curated RBI-verified Digital Lending App (DLA) & Regulated Entity matcher."""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

from .models import DlaCheckResult, DlaEntry

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DLA_REGISTRY_PATH = DATA_DIR / "dla_registry.json"
RBI_DLA_DIRECT_URL = (
    "https://www.rbi.org.in/commonman/English/Scripts/DigitalLendingApps.aspx"
)

MIN_FUZZY_MATCH_SCORE = 0.74
CORPORATE_NOISE_TOKENS = frozenset(
    {"limited", "ltd", "private", "pvt", "india", "services", "financial"}
)


def _normalize_text(value: str) -> str:
    """Lowercase and normalize spacing/punctuation for resilient matching."""
    cleaned = re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()
    return re.sub(r"\s+", " ", cleaned)


def _core_tokens(value: str) -> set[str]:
    """Extract informative brand/entity tokens excluding generic corporate suffixes."""
    tokens = {tok for tok in _normalize_text(value).split() if tok}
    core = tokens - CORPORATE_NOISE_TOKENS
    return core if core else tokens


@lru_cache(maxsize=1)
def load_dla_registry() -> tuple[DlaEntry, ...]:
    """Load curated search-verified DLA registry entries from JSON."""
    with DLA_REGISTRY_PATH.open("r", encoding="utf-8") as handle:
        raw: dict[str, object] = json.load(handle)
    raw_entries = raw.get("entries")
    if not isinstance(raw_entries, list):
        return ()
    entries: list[DlaEntry] = []
    for item in raw_entries:
        if isinstance(item, dict):
            entries.append(DlaEntry.model_validate(item))
    return tuple(entries)


def _score_candidate(query: str, entry: DlaEntry) -> float:
    """Compute deterministic similarity score in [0.0, 1.0] for an entry."""
    norm_query = _normalize_text(query)
    if not norm_query:
        return 0.0

    query_tokens = _core_tokens(norm_query)
    candidates = [entry.app_name, *entry.aliases, entry.regulated_entity, entry.lsp_name]

    best = 0.0
    for idx, candidate in enumerate(candidates):
        norm_cand = _normalize_text(candidate)
        if not norm_cand:
            continue
        if norm_query == norm_cand:
            return 1.0

        cand_tokens = _core_tokens(norm_cand)
        if query_tokens and cand_tokens:
            if query_tokens == cand_tokens:
                # Slightly prefer direct app_name/alias match over generic RE match
                return 0.99 if idx <= len(entry.aliases) else 0.96
            if query_tokens.issubset(cand_tokens) or cand_tokens.issubset(query_tokens):
                overlap_ratio = len(query_tokens & cand_tokens) / max(
                    len(query_tokens), len(cand_tokens)
                )
                # Guard short single-character overlaps
                if len(norm_query) >= 3 and (
                    len(query_tokens) >= 2
                    or len(norm_query) >= 4
                    or norm_query in cand_tokens
                ):
                    score = 0.80 + 0.17 * overlap_ratio
                    best = max(best, score)

        seq_ratio = SequenceMatcher(None, norm_query, norm_cand).ratio()
        if seq_ratio >= MIN_FUZZY_MATCH_SCORE:
            best = max(best, round(seq_ratio * 0.94, 4))

    return round(min(1.0, best), 4)


def search_dla_entries(
    query: str,
    limit: int = 10,
    entries: Sequence[DlaEntry] | None = None,
) -> list[DlaEntry]:
    """Return matching curated RBI DLA entries sorted by relevance."""
    norm_query = _normalize_text(query)
    source_entries = entries if entries is not None else load_dla_registry()
    if not norm_query:
        return list(source_entries[:limit])

    scored: list[tuple[float, DlaEntry]] = []
    for entry in source_entries:
        score = _score_candidate(norm_query, entry)
        if score >= 0.55 or norm_query in _normalize_text(
            f"{entry.app_name} {' '.join(entry.aliases)} {entry.regulated_entity}"
        ):
            scored.append((score, entry))

    scored.sort(key=lambda pair: (-pair[0], pair[1].app_name))
    return [entry for _, entry in scored[:limit]]


def check_lender_dla(lender_name: str) -> DlaCheckResult:
    """Verify lender/app against curated RBI DLA list with direct RBI portal fallback."""
    cleaned = lender_name.strip()
    if not cleaned:
        return DlaCheckResult(
            status="NOT_FOUND_IN_CURATED_TOP150",
            match_score=0.0,
            matched_app=None,
            rbi_direct_check_url=RBI_DLA_DIRECT_URL,
            warning_en=(
                "No lender or app name provided. Verify the exact Regulated Entity (Bank/NBFC) "
                "on RBI's official Citizen's Corner DLA Directory before sharing KYC."
            ),
            warning_hi=(
                "ऋणदाता ऐप का नाम दर्ज नहीं है। KYC या दस्तावेज़ साझा करने से पहले RBI की आधिकारिक DLA सूची जांचें।"
            ),
        )

    best_score = 0.0
    best_entry: DlaEntry | None = None
    for entry in load_dla_registry():
        score = _score_candidate(cleaned, entry)
        if score > best_score:
            best_score = score
            best_entry = entry

    if best_entry is not None and best_score >= MIN_FUZZY_MATCH_SCORE:
        return DlaCheckResult(
            status="VERIFIED_IN_CURATED_RBI_LIST",
            match_score=best_score,
            matched_app=best_entry,
            rbi_direct_check_url=RBI_DLA_DIRECT_URL,
            warning_en="",
            warning_hi="",
        )

    return DlaCheckResult(
        status="NOT_FOUND_IN_CURATED_TOP150",
        match_score=best_score,
        matched_app=None,
        rbi_direct_check_url=RBI_DLA_DIRECT_URL,
        warning_en=(
            f"'{cleaned}' was not found in KarzSach's curated verified subset. "
            "Do NOT assume approval or share contacts/gallery permissions; verify directly on RBI's CIMS DLA portal or report suspicious apps at cybercrime.gov.in / 1930."
        ),
        warning_hi=(
            f"'{cleaned}' KarzSach की सत्यापित सूची में नहीं मिला। बिना RBI की आधिकारिक वेबसाइट पर जांच किए KYC, कॉन्टैक्ट्स या गैलरी की अनुमति न दें।"
        ),
    )
