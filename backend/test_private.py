import secrets
import unittest
from unittest.mock import patch
from typing import Any

import psycopg
from fastapi.testclient import TestClient
from psycopg.rows import dict_row

import importer
from auth import Auth, Grant
from permissions import project
from private_access import COOKIE, ORIGIN, private_app


class PrivateRequests(unittest.TestCase):
    def test_reject_out_of_scope_results(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            importer.load(db)
            with db.cursor(row_factory=dict_row) as cur:
                records = cur.execute("""
                    SELECT DISTINCT ON (store_id) tenant, store_id, sku_id,
                           fields->>'system_stock_units' AS system_stock_units,
                           fields->>'inventory_snapshot_at' AS inventory_snapshot_at,
                           source_id, kind, ordinal, sha256, imported_at::text AS imported_at
                    FROM historical.observation JOIN evidence.record
                    USING (tenant, kind, source_id, ordinal)
                    WHERE tenant='meridian'
                    ORDER BY store_id, source_id LIMIT 2
                """).fetchall()
            first, second = records
            store = first["store_id"]
            grant = Grant("meridian", "planner", frozenset([store, second["store_id"]]))
            visible = {"store_id", "sku_id", "system_stock_units", "inventory_snapshot_at",
                       "kind", "source_id"}
            self.assertTrue(project(grant, "search", store, first["sku_id"], [first])
                            == [{key: first[key] for key in visible}])
            self.assertFalse(project(grant, "search", store, first["sku_id"], records))
            self.assertFalse(project(grant, "detail", store, second["source_id"], [first]))
            empty = Grant("meridian", "planner", frozenset())
            self.assertFalse(project(empty, "search", store, first["sku_id"], [first]))

    def test_scoped_http(self) -> None:
        with psycopg.connect() as db, db.transaction(force_rollback=True):
            importer.load(db)
            db.execute((importer.HERE / "002_access.sql").read_text())
            row = db.execute("""
                SELECT store_id, sku_id, source_id FROM historical.observation
                WHERE tenant='meridian' LIMIT 1
            """).fetchone()
            assert row
            store, sku, source = row
            other = db.execute("""
                SELECT source_id FROM historical.observation
                WHERE tenant='northstar' AND kind='tickets' LIMIT 1
            """).fetchone()
            assert other
            different = db.execute("""
                SELECT store_id, source_id FROM historical.observation
                WHERE tenant='meridian' AND store_id <> %s LIMIT 1
            """, (store,)).fetchone()
            assert different
            db.execute("CREATE ROLE atlas_http_test NOLOGIN IN ROLE atlas_planner")
            db.execute("""
                INSERT INTO private.access_grant(principal,tenant,location)
                VALUES ('atlas_http_test'::regrole,'meridian',%s)
            """, (store,))
            db.execute("SET LOCAL ROLE atlas_http_test")
            name = secrets.token_urlsafe(16)
            password = secrets.token_urlsafe(32)
            now = 0.0
            auth = Auth(clock=lambda: now)
            auth.provision(name, password, Grant("meridian", "planner", frozenset([store])))

            def lookup(actor: str, action: str, location: str, key: str) -> list[dict[str, Any]]:
                if actor != name:
                    return []
                with db.cursor(row_factory=dict_row) as cur:
                    return cur.execute("""
                        SELECT tenant, store_id, sku_id, system_stock_units, inventory_snapshot_at,
                               source_id, kind, ordinal, sha256, imported_at::text AS imported_at
                        FROM private.stock WHERE store_id=%s AND
                        CASE WHEN %s='search' THEN sku_id ELSE source_id END = %s
                        ORDER BY source_id
                    """, (location, action, key)).fetchall()

            client = TestClient(private_app(auth, lookup), base_url=ORIGIN)
            params = {"store": store, "id": source}
            credentials = {"name": name, "password": password}
            headers = {"origin": ORIGIN}
            missing = client.get("/detail", params=params)
            self.assertEqual(missing.status_code, 404)
            self.assertEqual(client.post("/login", json=credentials).status_code, 404)
            response = client.post("/login", json=credentials, headers=headers)
            self.assertEqual(response.status_code, 200)
            for flag in ("Secure", "HttpOnly", "SameSite=strict", "Path=/"):
                self.assertIn(flag, response.headers["set-cookie"])
            token = client.cookies[COOKIE]
            result = client.get("/detail", params=params)
            self.assertEqual(result.status_code, 200)
            self.assertTrue(result.json()[0]["source_id"] == source)
            self.assertEqual(set(result.json()[0]), {
                "store_id", "sku_id", "system_stock_units", "inventory_snapshot_at",
                "source_id", "kind", "ordinal", "sha256", "imported_at",
            })
            self.assertEqual(result.headers["cache-control"], "no-store")
            self.assertTrue(auth.events[-1].allowed)
            self.assertEqual(client.get("/search", params=dict(params, id=sku)).status_code, 200)
            for path, query in [
                ("/detail", {"store": different[0], "id": different[1]}),
                ("/search", {"store": different[0], "id": sku}),
                ("/detail", dict(params, tenant="northstar")),
                ("/detail", dict(params, id=other[0])),
                ("/detail", dict(params, id="")),
                ("/search", dict(params, role="planner")),
                ("/admin", params),
            ]:
                denied = client.get(path, params=query)
                self.assertEqual(denied.status_code, missing.status_code)
                self.assertEqual(denied.content, missing.content)
                self.assertEqual(denied.headers, missing.headers)
            self.assertEqual(client.post("/logout", headers=headers).status_code, 404)
            self.assertEqual(client.post("/logout", headers={
                **headers, "x-csrf-token": response.json()["csrf"]
            }).status_code, 204)
            self.assertIsNone(auth.resolve(token))
            roles = ("coordinator", "planner", "manager", "service", "admin", "unknown")
            cases = [(t, r) for t in ("northstar", "meridian") for r in roles]
            for version, (tenant, role) in enumerate(cases, 2):
                auth.change_grant(name, Grant(tenant, role, frozenset([store]), version))
                self.assertEqual(client.post("/login", json=credentials, headers=headers).status_code, 200)
                expected = 200 if (tenant, role) == ("meridian", "planner") else 404
                for path, key in (("/search", sku), ("/detail", source), ("/admin", source)):
                    with self.subTest(tenant=tenant, role=role, path=path):
                        reply = client.get(path, params=dict(params, id=key))
                        self.assertEqual(reply.status_code, 404 if path == "/admin" else expected)
                        if reply.status_code == 404:
                            self.assertEqual(reply.content, missing.content)
                            self.assertEqual(reply.headers, missing.headers)
            auth.change_grant(name, Grant("meridian", "planner", frozenset([store]), 20))
            self.assertEqual(client.post("/login", json=credentials, headers=headers).status_code, 200)
            now += Auth.IDLE
            expired = client.get("/detail", params=params)
            self.assertEqual(expired.status_code, 404)
            self.assertEqual(expired.content, missing.content)
            self.assertFalse(auth.events[-1].allowed)
            self.assertEqual(client.post("/login", json=credentials, headers=headers).status_code, 200)
            audit = auth.audit

            def revoke_before_audit(session: str, action: str, allowed: bool) -> bool:
                self.assertTrue(allowed)
                auth.revoke(name)
                return audit(session, action, allowed)

            with patch.object(auth, "audit", side_effect=revoke_before_audit):
                revoked = client.get("/detail", params=params)
            self.assertEqual(revoked.status_code, 404)
            self.assertEqual(revoked.content, missing.content)
            self.assertEqual(revoked.headers, missing.headers)
            self.assertFalse(auth.events[-1].allowed)
            self.assertEqual(client.get("/detail", params=params).status_code, 404)
            for sensitive in (name, password, token, source, other[0]):
                self.assertFalse(sensitive in repr(auth.events))
