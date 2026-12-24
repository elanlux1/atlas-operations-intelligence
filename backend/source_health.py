"""Offline import checks only. No application role or route has access."""
from dataclasses import dataclass
from datetime import datetime
from typing import Any

import psycopg

from importer import SOURCES


@dataclass(frozen=True, slots=True)
class ImportSummary:
    kind: str
    imported_at: datetime
    rows: int
    missing_stock: int
    missing_snapshot: int


def meridian_import(db: psycopg.Connection[tuple[Any, ...]]) -> tuple[ImportSummary, ...] | None:
    """Check both pinned Meridian sources after admission. Never report partial totals."""
    expected = {key: source for key, source in SOURCES.items() if source["tenant"] == "meridian"}
    rows = db.execute("""
        SELECT s.kind, s.sha256, s.row_count, s.imported_at, count(r.ordinal),
               count(*) FILTER (WHERE nullif(btrim(r.fields->>'system_stock_units'), '') IS NULL),
               count(*) FILTER (WHERE nullif(btrim(r.fields->>'inventory_snapshot_at'), '') IS NULL)
        FROM evidence.source s LEFT JOIN evidence.record r USING (tenant, kind)
        WHERE s.tenant = 'meridian'
        GROUP BY s.tenant, s.kind ORDER BY s.kind
    """).fetchall()
    if len(rows) != len(expected):
        return None
    summaries = []
    for kind, digest, declared, stamp, count, stock, snapshot in rows:
        source = expected.get(kind)
        if (not source or digest != source["sha256"]
                or declared != source["rows"] or count != declared):
            return None
        summaries.append(ImportSummary(kind, stamp, count, stock, snapshot))
    return tuple(summaries)
