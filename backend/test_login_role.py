"""A real second connection needs committed grants. Disposable cluster only."""
import os
import secrets
import unittest

import psycopg
from psycopg import sql
from psycopg.rows import dict_row
from typing import Any

from auth import Auth, Grant
from test_tls import https_client

import importer

DATABASE = "atlas_security_test"


@unittest.skipUnless(os.environ.get("PGDATABASE") == DATABASE, "requires disposable cluster")
class LoginIsolation(unittest.TestCase):
    def test_non_owner_connection(self) -> None:
        password = secrets.token_urlsafe(32)
        with psycopg.connect(autocommit=True) as admin:
            self.assertEqual(admin.execute("SELECT current_database()").fetchone(), (DATABASE,))
            with admin.transaction():
                importer.load(admin)
                admin.execute((importer.HERE / "002_access.sql").read_text())
                admin.execute("SET LOCAL log_statement = 'none'")
                admin.execute("SET LOCAL log_min_duration_statement = -1")
                admin.execute("SET LOCAL log_min_duration_sample = -1")
                admin.execute("SET LOCAL log_min_error_statement = 'panic'")
                # libpq builds a SCRAM verifier locally. The random password
                # is never interpolated into SQL or sent as a SQL parameter.
                verifier = admin.pgconn.encrypt_password(
                    password.encode(), b"atlas_login_test", b"scram-sha-256"
                ).decode()
                admin.execute(sql.SQL("""
                    CREATE ROLE atlas_login_test LOGIN NOSUPERUSER NOBYPASSRLS
                    NOCREATEDB NOCREATEROLE NOREPLICATION IN ROLE atlas_planner
                    PASSWORD {}
                """).format(sql.Literal(verifier)))
                sample = admin.execute("""
                    SELECT store_id, count(*) FROM historical.observation
                    WHERE tenant='meridian' AND store_id IS NOT NULL
                    GROUP BY store_id ORDER BY store_id LIMIT 1
                """).fetchone()
                assert sample is not None
                store, count = sample
                admin.execute("""
                    INSERT INTO private.access_grant (principal, tenant, location)
                    VALUES ('atlas_login_test'::regrole, 'meridian', %s)
                """, (store,))

            try:
                with psycopg.connect(
                    user="atlas_login_test", password=password, autocommit=True
                ) as reader:
                    self.assertEqual(reader.execute("""
                        SELECT current_user = session_user, current_user = 'atlas_login_test',
                               NOT rolsuper, NOT rolbypassrls, NOT rolcreaterole,
                               NOT pg_has_role(current_user, 'atlas_projection_owner', 'MEMBER')
                        FROM pg_roles WHERE rolname=current_user
                    """).fetchone(), (True,) * 6)
                    self.assertEqual(reader.execute("""
                        SELECT count(*), bool_and(tenant='meridian' AND store_id=%s)
                        FROM private.stock
                    """, (store,)).fetchone(), (count, True))
                    for query in (
                        "SET ROLE atlas_projection_owner",
                        "SET ROLE postgres",
                        "SELECT * FROM evidence.record",
                        "SELECT * FROM evidence.source",
                        "SELECT * FROM historical.observation",
                        "SELECT * FROM private.access_grant",
                        "UPDATE private.access_grant SET enabled=false WHERE false",
                        "CREATE TABLE private.forbidden (id integer)",
                    ):
                        with self.subTest(query=query), self.assertRaises(
                            psycopg.errors.InsufficientPrivilege
                        ):
                            reader.execute(query)
                    reader.execute("SET ROLE atlas_planner")
                    self.assertFalse(reader.execute("SELECT 1 FROM private.stock").fetchall())
                    reader.execute("RESET ROLE")
                    self.assertEqual(reader.execute(
                        "SELECT count(*) FROM private.stock"
                    ).fetchone(), (count,))
                    if os.getenv("ATLAS_TLS_TEST"):
                        self.check_https_binding(admin, reader, store)
                    else:
                        self.revoke_reader(admin, reader)
            finally:
                # The setup transaction fails on any preexisting schema/roles.
                # Remove only its own access objects, keeping the evidence intact.
                with admin.transaction():
                    admin.execute("""
                        DROP ROLE atlas_login_test;
                        DROP VIEW private.stock;
                        DROP POLICY planner_scope ON evidence.record;
                        ALTER TABLE evidence.record DISABLE ROW LEVEL SECURITY;
                        DROP TABLE private.access_grant;
                        DROP SCHEMA private;
                        REVOKE USAGE ON SCHEMA evidence FROM atlas_projection_owner;
                        REVOKE ALL ON evidence.record, evidence.source FROM atlas_projection_owner;
                        DROP ROLE atlas_projection_owner, atlas_planner;
                    """)

    def check_https_binding(self, admin: psycopg.Connection[Any],
                            reader: psycopg.Connection[Any], store: str) -> None:
        sample = reader.execute("""
            SELECT sku_id, source_id FROM private.stock
            WHERE store_id=%s AND sku_id IS NOT NULL ORDER BY source_id LIMIT 1
        """, (store,)).fetchone()
        assert sample
        sku, source = sample
        auth = Auth()
        grant = Grant("meridian", "planner", frozenset([store]))
        password = secrets.token_urlsafe(32)
        name = reader.info.user
        unbound = secrets.token_hex(16)
        for principal in (name, unbound):
            auth.provision(principal, password, grant)

        def lookup(actor: str, action: str, location: str, key: str) -> list[dict[str, Any]]:
            if action != "search":
                return []
            with reader.cursor(row_factory=dict_row) as cur:
                return cur.execute("""
                    SELECT tenant, store_id, sku_id, system_stock_units, inventory_snapshot_at,
                           source_id, kind, ordinal, sha256, imported_at::text AS imported_at
                    FROM private.stock
                    WHERE current_user = session_user AND session_user::text = %s
                      AND store_id = %s AND sku_id = %s
                """, (actor, location, key)).fetchall()

        with https_client(auth, lookup) as (client, origin):
            params = {"store": store, "id": sku}
            for principal in (unbound, name):
                login = client.post("/login", headers={"origin": origin},
                                    json={"name": principal, "password": password})
                self.assertEqual(login.status_code, 200)
                response = client.get("/search", params=params)
                if principal == unbound:
                    self.assertEqual(response.status_code, 404)
                    self.assertFalse(response.content)
                else:
                    self.assertEqual(response.status_code, 200)
                    rows = response.json()
                    self.assertTrue(any(row["source_id"] == source for row in rows))
                    for row in rows:
                        self.assertEqual(set(row), {
                            "sku_id", "store_id", "system_stock_units",
                            "inventory_snapshot_at", "kind", "source_id",
                        })
            self.revoke_reader(admin, reader)
            denied = client.get("/search", params=params)
            self.assertEqual(denied.status_code, 404)
            self.assertFalse(denied.content)

    def revoke_reader(self, admin: psycopg.Connection[Any], reader: psycopg.Connection[Any]) -> None:
        admin.execute("""
            UPDATE private.access_grant SET enabled=false
            WHERE principal='atlas_login_test'::regrole
        """)
        self.assertFalse(reader.execute("SELECT 1 FROM private.stock").fetchall())
