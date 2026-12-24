import unittest
from unittest.mock import patch

import psycopg

import importer
from main import app, health
from source_health import meridian_import


class Foundation(unittest.TestCase):
    def test_only_health(self) -> None:
        self.assertEqual([getattr(route, "path") for route in app.routes], ["/health"])
        self.assertEqual(health(), {"status": "ok"})

    def test_partial_import_has_no_summary(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            db.execute((importer.HERE / "001_history.sql").read_text())
            self.assertIsNone(meridian_import(db))
            kind = next(k for k, s in importer.SOURCES.items() if s["tenant"] == "meridian")
            importer.admit(db, kind)
            self.assertIsNone(meridian_import(db))

    def test_historical_import(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            before = db.execute("SELECT to_regclass('evidence.source')").fetchall()
            # Simulate unavailable input after one file, without altering evidence.
            verify = importer.verified_bytes
            with patch.object(importer, "verified_bytes", side_effect=[
                verify(importer.SOURCES["exceptions"]), FileNotFoundError()
            ]), self.assertRaises(FileNotFoundError):
                importer.load(db)
            self.assertEqual(before, db.execute("SELECT to_regclass('evidence.source')").fetchall())

            importer.load(db)
            audit = "SELECT kind, imported_at, sha256 FROM evidence.source ORDER BY kind"
            first = db.execute(audit).fetchall()
            summary = meridian_import(db)
            assert summary is not None
            expected = {kind: stamp for kind, stamp, _ in first
                        if importer.SOURCES[kind]["tenant"] == "meridian"}
            self.assertEqual({s.kind: s.imported_at for s in summary}, expected)
            self.assertEqual(len(summary), 2)
            self.assertEqual(sum(s.rows for s in summary), 1125)
            for s in summary:
                self.assertEqual(s.rows, importer.SOURCES[s.kind]["rows"])
                self.assertEqual((s.missing_stock, s.missing_snapshot), (0, 0))
            importer.load(db)
            self.assertEqual(first, db.execute(audit).fetchall())
            self.assertEqual(meridian_import(db), summary)
            self.assertEqual(len(first), 8)
            counts: dict[str, int] = dict(db.execute(
                "SELECT kind,count(*) FROM historical.observation GROUP BY kind"
            ).fetchall())
            self.assertEqual(counts, {k: v["rows"] for k, v in importer.SOURCES.items()})
            self.assertEqual(sum(counts.values()), 59239)

            links = db.execute("""
                SELECT kind, field, count(validated_id),
                       count(*) FILTER (WHERE state='blank'),
                       count(*) FILTER (WHERE state='broken'),
                       count(*) FILTER (WHERE state='conflict')
                FROM historical.relationship GROUP BY kind, field
            """)
            self.assertEqual(set(links.fetchall()), {
                ("exceptions", "shipment_id", 1865, 0, 0, 0),
                ("tickets", "shipment_id", 1169, 0, 0, 0),
                ("investigation_events", "shipment_id", 5401, 0, 0, 0),
                ("reopen_events", "shipment_id", 157, 0, 0, 0),
                ("tickets", "exception_id", 1121, 45, 3, 0),
                ("investigation_events", "exception_id", 5202, 185, 12, 2),
                ("reopen_events", "exception_id", 157, 0, 0, 0),
                ("ticket_status_history", "ticket_id", 5957, 0, 0, 0),
                ("investigation_events", "ticket_id", 5398, 0, 1, 2),
                ("reopen_events", "ticket_id", 157, 0, 0, 0),
                ("tickets", "parent_ticket_id", 65, 1104, 0, 0),
                ("exceptions", "related_exception_id", 17, 1848, 0, 0),
            })
            anomalies = db.execute("""
                SELECT source_id, state FROM historical.relationship
                WHERE kind='investigation_events' AND field='ticket_id'
                AND validated_id IS NULL ORDER BY source_id
            """)
            self.assertEqual(anomalies.fetchall(), [
                ("INV-2001015", "conflict"), ("INV-2001366", "broken"),
                ("INV-2002981", "conflict"),
            ])
            shortages = db.execute("""
                SELECT count(DISTINCT source_id), count(DISTINCT reported_shipment_id),
                       count(DISTINCT store_id), count(DISTINCT sku_id),
                       count(*) FILTER (WHERE 'physical_count_units'=ANY(blank_fields)),
                       count(*) FILTER (WHERE 'replacement_received_at'=ANY(blank_fields))
                FROM historical.observation WHERE tenant='meridian'
            """)
            self.assertEqual(shortages.fetchone(), (1125, 1125, 179, 636, 305, 472))
            with self.assertRaises(psycopg.errors.RaiseException), db.transaction():
                db.execute("UPDATE evidence.record SET ordinal=ordinal WHERE false")
