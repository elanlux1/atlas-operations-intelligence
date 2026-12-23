import secrets
import unittest
from typing import Any

import psycopg
from fastapi.testclient import TestClient
from psycopg.rows import dict_row

import importer
from auth import Auth, Grant
from private_access import COOKIE, ORIGIN, private_app


class PrivateRequests(unittest.TestCase):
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
            db.execute("CREATE ROLE atlas_http_test NOLOGIN IN ROLE atlas_planner")
            db.execute("""
                INSERT INTO private.access_grant(principal,tenant,location)
                VALUES ('atlas_http_test'::regrole,'meridian',%s)
            """, (store,))
            db.execute("SET LOCAL ROLE atlas_http_test")
            name = secrets.token_urlsafe(16)
            password = secrets.token_urlsafe(32)
            auth = Auth()
            auth.provision(name, password, Grant("meridian", "planner", frozenset([store])))

            def lookup(actor: str, action: str, location: str, key: str) -> list[dict[str, Any]]:
                if actor != name:
                    return []
                with db.cursor(row_factory=dict_row) as cur:
                    return cur.execute("""
                        SELECT store_id, sku_id, system_stock_units, inventory_snapshot_at,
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
            self.assertEqual(result.headers["cache-control"], "no-store")
            self.assertTrue(auth.events[-1].allowed)
            self.assertEqual(client.get("/search", params=dict(params, id=sku)).status_code, 200)
            for path, query in [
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
            for version, (tenant, role) in enumerate([
                ("northstar", "planner"), ("meridian", "admin"), ("meridian", "planner")
            ], 2):
                auth.change_grant(name, Grant(tenant, role, frozenset([store]), version))
                self.assertEqual(client.post("/login", json=credentials, headers=headers).status_code, 200)
                if version == 4:
                    auth.revoke(name)
                self.assertEqual(client.get("/detail", params=params).status_code, 404)
            for sensitive in (name, password, token, source, other[0]):
                self.assertFalse(sensitive in repr(auth.events))
