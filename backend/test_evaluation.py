"""Replay admitted observations inside the rollback-only security suite."""
import unittest
from typing import Any
from datetime import datetime, timezone

import psycopg
from psycopg.rows import dict_row

import importer
from auth import Grant
from evaluation import assess_shortage


class Evaluation(unittest.TestCase):
    def test_scoped_policy_gap(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            importer.load(db)
            with db.cursor(row_factory=dict_row) as cur:
                rows = cur.execute("""
                    SELECT tenant, store_id, sku_id, kind, source_id, ordinal, sha256,
                           imported_at::text AS imported_at,
                           fields->>'system_stock_units' AS system_stock_units,
                           fields->>'inventory_snapshot_at' AS inventory_snapshot_at
                    FROM historical.observation JOIN evidence.record
                    USING (tenant, kind, source_id, ordinal)
                    WHERE tenant='meridian'
                    ORDER BY store_id, sku_id, kind, source_id
                """).fetchall()
            groups: dict[tuple[str, str], list[dict[str, Any]]] = {}
            for row in rows:
                groups.setdefault((row["store_id"], row["sku_id"]), []).append(row)
            (store, sku), pair = next(item for item in groups.items() if len(item[1]) == 2)
            grant = Grant("meridian", "planner", frozenset([store]))
            now = datetime.now(timezone.utc)
            result = assess_shortage(grant, store, sku, pair, now)
            assert result is not None
            self.assertEqual(result, assess_shortage(grant, store, sku, pair[::-1], now))
            self.assertEqual(result.outcome, "not_evaluated")
            self.assertIsNone(result.policy_version)
            self.assertIn("missing_shortage_policy", result.reasons)
            self.assertEqual((result.authority, result.freshness), ("unknown", "unknown"))
            self.assertTrue([(r.kind, r.source_id, r.field, r.sha256, r.ordinal)
                             for r in result.evidence] == [
                (r["kind"], r["source_id"], field, r["sha256"], r["ordinal"])
                for r in pair for field in ("inventory_snapshot_at", "system_stock_units")
            ])
            single = next(group for group in groups.values() if len(group) == 1)
            one = single[0]
            scoped = Grant("meridian", "planner", frozenset([one["store_id"]]))
            assessment = assess_shortage(scoped, one["store_id"], one["sku_id"], single, now)
            assert assessment is not None
            self.assertEqual(len(assessment.evidence), 2)
            outside = next(r for r in rows if r["store_id"] != store)
            other = next(r for r in rows if r["store_id"] == store and r["sku_id"] != sku)
            invalid_sets: list[list[dict[str, Any]]] = [[], pair + [outside], pair + [other], pair * 2]
            for invalid in invalid_sets:
                self.assertIsNone(assess_shortage(grant, store, sku, invalid, now))
            denied = Grant("meridian", "planner", frozenset())
            self.assertIsNone(assess_shortage(denied, store, sku, pair, now))
            self.assertIsNone(assess_shortage(grant, store, sku, pair, now.replace(tzinfo=None)))
