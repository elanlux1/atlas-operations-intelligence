"""Private ENG-05 shortage assessment for trusted historical lookup results only."""
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Literal, Final

from pydantic import ValidationError

from auth import Grant
from permissions import project

FIELDS: Final[tuple[Literal["inventory_snapshot_at"], Literal["system_stock_units"]]] = (
    "inventory_snapshot_at", "system_stock_units",
)


@dataclass(frozen=True, order=True, slots=True)
class EvidenceRef:
    kind: str
    source_id: str
    field: Literal["inventory_snapshot_at", "system_stock_units"]
    sha256: str
    ordinal: int


@dataclass(frozen=True, slots=True)
class ShortageAssessment:
    store_id: str
    sku_id: str
    as_of: datetime
    evidence: tuple[EvidenceRef, ...]
    reasons: tuple[str, ...]
    contract_version: Literal[1] = 1
    question: Literal["store_shortage"] = "store_shortage"
    # No approved policy exists. Keep evaluated outcomes unrepresentable here.
    policy_version: None = None
    outcome: Literal["not_evaluated"] = "not_evaluated"
    freshness: Literal["unknown"] = "unknown"
    authority: Literal["unknown"] = "unknown"


def assess_shortage(grant: Grant, store: str, sku: str,
                    records: list[dict[str, Any]], as_of: datetime) -> ShortageAssessment | None:
    """Return no metadata on denial. Call only with server-side rows and an active grant."""
    if not records or as_of.utcoffset() is None:
        return None
    try:
        # Reuse the search boundary before retaining any internal provenance.
        rows = project(grant, "search", store, sku, records)
    except ValidationError:
        return None
    if not rows or len({(r["kind"], r["source_id"]) for r in rows}) != len(rows):
        return None

    reasons = {"missing_shortage_policy", "missing_freshness_rule", "missing_authority_rule"}
    refs: list[EvidenceRef] = []
    for row, original in zip(rows, records, strict=True):
        if not row["source_id"]:
            return None
        for field in FIELDS:
            if not row[field]:
                reasons.add(f"missing_{field}")
                continue
            refs.append(EvidenceRef(row["kind"], row["source_id"], field,
                                    original["sha256"], original["ordinal"]))
    return ShortageAssessment(store, sku, as_of.astimezone(timezone.utc),
                              tuple(sorted(refs)), tuple(sorted(reasons)))
