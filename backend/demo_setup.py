"""One-shot, offline D-31 provisioning for a fresh disposable PostgreSQL cluster."""
import json
import os
import secrets
import sys
from typing import Any

import psycopg
from psycopg import sql

import importer
from source_health import meridian_import

DATABASE = "atlas_d31"


def login(db: psycopg.Connection[tuple[Any, ...]], name: str, role: str) -> str:
    password = secrets.token_urlsafe(32)
    verifier = db.pgconn.encrypt_password(
        password.encode(), name.encode(), b"scram-sha-256"
    ).decode()
    db.execute(sql.SQL("""
        CREATE ROLE {} LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE
        NOREPLICATION IN ROLE {} PASSWORD {}
    """).format(sql.Identifier(name), sql.Identifier(role), sql.Literal(verifier)))
    return password


def provision_health(db: psycopg.Connection[tuple[Any, ...]]) -> str:
    """Freeze just the two approved summaries in the offline setup transaction."""
    summaries = meridian_import(db)
    if not summaries or len(summaries) != 2:
        raise RuntimeError("Meridian import summary unavailable")
    db.execute((importer.HERE / "004_health.sql").read_text())
    for source in summaries:
        db.execute("""
            INSERT INTO atlas_health.summary
                (kind, imported_at, rows, missing_stock, missing_snapshot)
            VALUES (%s, %s, %s, %s, %s)
        """, (source.kind, source.imported_at, source.rows,
              source.missing_stock, source.missing_snapshot))
    return login(db, "atlas_health_login", "atlas_health_reader")


def provision() -> dict[str, str]:
    if os.environ.get("PGDATABASE") != DATABASE:
        raise RuntimeError("Disposable D-31 database required")
    with psycopg.connect() as db, db.transaction():
        if db.execute("SELECT current_database()").fetchone() != (DATABASE,):
            raise RuntimeError("Wrong database")
        db.execute("SELECT pg_advisory_xact_lock(27001)")
        if db.execute("""
            SELECT 1 FROM pg_namespace
            WHERE nspname IN ('evidence', 'historical', 'private', 'atlas_audit', 'atlas_health')
        """).fetchone():
            raise RuntimeError("Fresh cluster required")
        db.execute("SET LOCAL log_statement = 'none'")
        db.execute("SET LOCAL log_min_duration_statement = -1")
        db.execute("SET LOCAL log_min_duration_sample = -1")
        db.execute("SET LOCAL log_min_error_statement = 'panic'")
        importer.load(db)
        db.execute((importer.HERE / "002_access.sql").read_text())
        db.execute((importer.HERE / "003_audit.sql").read_text())
        # Exercise paging with real observations. Ties favour supplied stock and snapshot.
        sample = db.execute("""
            SELECT fields->>'store_id' AS store, fields->>'sku_id' AS sku
            FROM evidence.record
            WHERE tenant='meridian' AND btrim(fields->>'store_id') <> ''
              AND btrim(fields->>'sku_id') <> ''
            GROUP BY 1, 2
            ORDER BY count(*) DESC, count(*) FILTER (
                WHERE btrim(fields->>'system_stock_units') <> ''
                  AND btrim(fields->>'inventory_snapshot_at') <> ''
            ) DESC, 1, 2
            LIMIT 1
        """).fetchone()
        if not sample:
            raise RuntimeError("No Meridian lookup available")
        store, sku = sample
        reader = login(db, "atlas_login_test", "atlas_planner")
        audit = login(db, "atlas_audit_login", "atlas_audit_writer")
        health = provision_health(db)
        db.execute("""
            INSERT INTO private.access_grant (principal, tenant, location)
            VALUES ('atlas_login_test'::regrole, 'meridian', %s)
        """, (store,))
    return {"store": store, "sku": sku, "reader_password": reader, "audit_password": audit,
            "health_password": health}


if __name__ == "__main__":
    if sys.stdout.isatty():
        raise SystemExit("Run through the isolated D-31 launcher")
    try:
        # The launcher captures stdout directly. Never print credentials to a terminal.
        print(json.dumps(provision()))
    except Exception as error:
        raise SystemExit(f"D-31 setup failed ({type(error).__name__})") from None
