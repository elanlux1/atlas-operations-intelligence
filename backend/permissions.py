"""Private ENG-02 policy. No account assignments or implicit tenant-wide access."""
from typing import Any

from pydantic import BaseModel, ConfigDict, PositiveInt

from auth import Grant
from importer import SOURCES

# The only enabled cells of the local test matrix. Missing entries deny.
READ_KEYS = {
    ("meridian", "planner", "search"): "sku_id",
    ("meridian", "planner", "detail"): "source_id",
}


SEARCH_FIELDS = frozenset({
    "sku_id", "store_id", "system_stock_units", "inventory_snapshot_at", "kind", "source_id",
})
DETAIL_FIELDS = SEARCH_FIELDS | {"ordinal", "sha256", "imported_at"}


class StockObservation(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    tenant: str
    store_id: str
    sku_id: str
    system_stock_units: str | None
    inventory_snapshot_at: str | None
    source_id: str
    kind: str
    ordinal: PositiveInt
    sha256: str
    imported_at: str


def permits(grant: Grant, action: str, store: str) -> bool:
    return (grant.tenant, grant.role, action) in READ_KEYS and store in grant.stores


def project(grant: Grant, action: str, store: str, key: str,
            records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Reject the entire response if a lookup violates the requested scope."""
    if not permits(grant, action, store) or not key or (action == "detail" and len(records) != 1):
        return []
    field = READ_KEYS[grant.tenant, grant.role, action]
    fields = {"search": SEARCH_FIELDS, "detail": DETAIL_FIELDS}[action]
    result = []
    for record in records:
        row = StockObservation.model_validate(record)
        source = SOURCES.get(row.kind)
        if (row.tenant != grant.tenant or row.store_id != store or getattr(row, field) != key
                or not source or source["tenant"] != grant.tenant
                or row.sha256 != source["sha256"] or row.ordinal > source["rows"]):
            return []
        result.append(row.model_dump(include=set(fields)))
    return result
