"""Rollback-only database policy tests using existing historical observations."""
import unittest

import psycopg

import importer
from demo_setup import provision_health
from source_health import meridian_import


class ProjectionAccess(unittest.TestCase):
    def test_summary_isolation(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            importer.load(db)
            db.execute((importer.HERE / "002_access.sql").read_text())
            db.execute((importer.HERE / "003_audit.sql").read_text())
            expected = meridian_import(db)
            assert expected is not None
            provision_health(db)
            query = """
                SELECT kind, imported_at, rows, missing_stock, missing_snapshot
                FROM atlas_health.summary ORDER BY kind
            """
            db.execute("SET LOCAL ROLE atlas_health_login")
            self.assertEqual(db.execute(query).fetchall(), [
                (s.kind, s.imported_at, s.rows, s.missing_stock, s.missing_snapshot)
                for s in expected
            ])
            for statement in (
                "SELECT * FROM evidence.record",
                "SELECT * FROM evidence.source",
                "SELECT * FROM historical.observation",
                "SELECT * FROM private.stock",
                "SELECT * FROM private.access_grant",
                "SELECT * FROM atlas_audit.events",
                "UPDATE atlas_health.summary SET rows=rows WHERE false",
                "DELETE FROM atlas_health.summary WHERE false",
                "INSERT INTO atlas_health.summary SELECT * FROM atlas_health.summary WHERE false",
                "CREATE TABLE atlas_health.unapproved (id int)",
            ):
                with self.subTest(statement=statement), self.assertRaises(
                    psycopg.errors.InsufficientPrivilege
                ), db.transaction():
                    db.execute(statement)
            db.execute("SET LOCAL ROLE atlas_planner")
            with self.assertRaises(psycopg.errors.InsufficientPrivilege), db.transaction():
                db.execute(query)
            db.execute("SET LOCAL ROLE atlas_audit_writer")
            with self.assertRaises(psycopg.errors.InsufficientPrivilege), db.transaction():
                db.execute(query)

    def test_scoped_read_and_denials(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            importer.load(db)
            db.execute((importer.HERE / "002_access.sql").read_text())
            db.execute("CREATE ROLE atlas_test_a NOLOGIN IN ROLE atlas_planner")
            db.execute("CREATE ROLE atlas_test_b NOLOGIN IN ROLE atlas_planner")
            db.execute("CREATE ROLE atlas_test_other NOLOGIN")
            # Find a shared SKU at two distinct stores in the admitted evidence.
            pair = db.execute("""
                SELECT sku_id, min(store_id), max(store_id)
                FROM historical.observation WHERE tenant='meridian'
                GROUP BY sku_id HAVING min(store_id) <> max(store_id)
                ORDER BY sku_id LIMIT 1
            """).fetchone()
            assert pair is not None
            sku, first, second = pair
            expected = db.execute("""
                SELECT tenant, fields->>'store_id', fields->>'sku_id',
                       fields->>'system_stock_units', fields->>'inventory_snapshot_at',
                       kind, source_id, ordinal, sha256, imported_at
                FROM evidence.record JOIN evidence.source USING (tenant, kind)
                WHERE tenant='meridian' AND fields->>'store_id'=%s
                ORDER BY source_id
            """, (first,)).fetchall()
            self.assertTrue(expected)
            db.execute("""
                INSERT INTO private.access_grant (principal, tenant, location)
                VALUES ('atlas_test_a'::regrole,'meridian',%s),
                       ('atlas_test_b'::regrole,'meridian',%s),
                       ('atlas_test_other'::regrole,'meridian',%s)
            """, (first, second, first))

            db.execute("SET LOCAL ROLE atlas_test_a")
            self.assertTrue(db.execute(
                "SELECT * FROM private.stock ORDER BY source_id"
            ).fetchall() == expected, "Unexpected projection or provenance")
            self.assertFalse(db.execute(
                "SELECT 1 FROM private.stock WHERE store_id=%s AND sku_id=%s",
                (second, sku),
            ).fetchall())
            self.assertFalse(db.execute(
                "SELECT 1 FROM private.stock WHERE tenant='northstar'"
            ).fetchall())
            with self.assertRaises(psycopg.errors.InsufficientPrivilege), db.transaction():
                meridian_import(db)
            for statement in (
                "SELECT * FROM evidence.record",
                "SELECT * FROM evidence.source",
                "SELECT * FROM historical.relationship",
                "SELECT * FROM private.access_grant",
                "UPDATE private.access_grant SET enabled=true WHERE false",
                "CREATE TABLE private.unapproved (id int)",
            ):
                with self.subTest(statement=statement), self.assertRaises(
                    psycopg.errors.InsufficientPrivilege
                ), db.transaction():
                    db.execute(statement)
            self.assertEqual(db.execute("""
                SELECT has_table_privilege('private.stock', 'INSERT,UPDATE,DELETE')
            """).fetchone(), (False,))

            # Same connection and same SKU, different grant and no retained access.
            db.execute("SET LOCAL ROLE atlas_test_b")
            self.assertEqual(db.execute(
                "SELECT DISTINCT store_id FROM private.stock WHERE sku_id=%s", (sku,)
            ).fetchall(), [(second,)])
            db.execute("SET LOCAL ROLE atlas_planner")
            self.assertFalse(db.execute("SELECT 1 FROM private.stock").fetchall())
            db.execute("SET LOCAL ROLE atlas_test_other")
            with self.assertRaises(psycopg.errors.InsufficientPrivilege), db.transaction():
                db.execute("SELECT 1 FROM private.stock")

            db.execute("RESET ROLE")
            db.execute("""
                UPDATE private.access_grant SET enabled=false
                WHERE principal='atlas_test_a'::regrole
            """)
            db.execute("SET LOCAL ROLE atlas_test_a")
            self.assertFalse(db.execute("SELECT 1 FROM private.stock").fetchall())
