"""Role-separated historical simulation. Never mount on the public health application."""
import hmac
import re
import secrets
from collections.abc import Awaitable, Callable, Iterator
from contextlib import contextmanager
from datetime import timezone
from pathlib import Path
from typing import Any

import psycopg
from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from psycopg.rows import dict_row
from pydantic import BaseModel, ConfigDict, Field

from auth import Auth, Grant, PostgresAudit
from importer import SOURCES
from permissions import permits, project

COOKIE = "__Host-atlas-demo"
READER = "atlas_login_test"
HEADERS = {
    "Cache-Control": "no-store",
    "Content-Security-Policy": (
        "default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
        "connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'; "
        "base-uri 'none'; form-action 'none'"
    ),
    "Referrer-Policy": "no-referrer",
    "X-Content-Type-Options": "nosniff",
}


class Credentials(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    name: str = Field(min_length=1, max_length=128)
    password: str = Field(min_length=1, max_length=1024)


class SummaryRequest(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class Shipment(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    shipment_id: str = Field(min_length=1, max_length=128)


class Search(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    sku: str = Field(min_length=1, max_length=128)
    page: int = Field(ge=1, le=1125)


class Investigation(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    sku: str = Field(min_length=1, max_length=128)
    kind: str = Field(min_length=1, max_length=128)
    source_id: str = Field(min_length=1, max_length=128)
    compare: bool


def select_observations(query: Investigation, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    # This scoped demo supports at most one counterpart. Never choose between
    # ambiguous records or assume that a shared SKU means a shared episode.
    keys = [(row["kind"], row["source_id"]) for row in rows]
    selected = (query.kind, query.source_id)
    if len(keys) > 2 or len(set(keys)) != len(keys) or selected not in keys:
        return []
    if query.compare and len(keys) != 2:
        return []
    return rows if keys[0] == selected else rows[::-1]


def denied() -> Response:
    return Response(status_code=404, headers=HEADERS)


@contextmanager
def reader(dsn: str) -> Iterator[psycopg.Connection[Any]]:
    with psycopg.connect(dsn, connect_timeout=5) as db:
        db.execute("SET TRANSACTION READ ONLY")
        db.execute("SET LOCAL statement_timeout = '5s'")
        identity = db.execute("""
            SELECT current_user = session_user AND session_user = %s
              AND NOT (rolsuper OR rolbypassrls OR rolcreaterole OR rolcreatedb OR rolreplication)
              AND pg_has_role(session_user, 'atlas_planner', 'MEMBER')
              AND NOT pg_has_role(session_user, 'atlas_projection_owner', 'MEMBER')
            FROM pg_catalog.pg_roles WHERE rolname = session_user
        """, (READER,)).fetchone()
        if identity != (True,):
            raise PermissionError
        yield db


@contextmanager
def health_reader(dsn: str) -> Iterator[psycopg.Connection[Any]]:
    with psycopg.connect(dsn, connect_timeout=5) as db:
        db.execute("SET TRANSACTION READ ONLY")
        db.execute("SET LOCAL statement_timeout = '5s'")
        identity = db.execute("""
            SELECT current_user = session_user AND session_user = 'atlas_health_login'
              AND NOT (rolsuper OR rolbypassrls OR rolcreaterole OR rolcreatedb OR rolreplication)
              AND pg_has_role(session_user, 'atlas_health_reader', 'MEMBER')
              AND NOT pg_has_role(session_user, 'atlas_planner', 'MEMBER')
              AND NOT pg_has_role(session_user, 'atlas_projection_owner', 'MEMBER')
            FROM pg_catalog.pg_roles WHERE rolname = session_user
        """).fetchone()
        if identity != (True,):
            raise PermissionError
        yield db


def health_rows(dsn: str) -> list[dict[str, Any]]:
    with health_reader(dsn) as db, db.cursor(row_factory=dict_row) as cur:
        rows = cur.execute("""
                SELECT kind, imported_at, rows, missing_stock, missing_snapshot
                FROM atlas_health.summary ORDER BY kind
            """).fetchall()
    expected = {k: v["rows"] for k, v in SOURCES.items() if v["tenant"] == "meridian"}
    if len(rows) != 2 or {r["kind"]: r["rows"] for r in rows} != expected:
        return []
    for row in rows:
        row["imported_at"] = row["imported_at"].astimezone(timezone.utc).isoformat()
    return rows


def create_app(origin: str, store: str, password: str, reader_dsn: str, audit_dsn: str,
               admin_password: str, health_dsn: str, *, hosted: bool = False,
               north: tuple[str, str, str, str] | None = None) -> FastAPI:
    health_params = psycopg.conninfo.conninfo_to_dict(health_dsn)
    params = psycopg.conninfo.conninfo_to_dict(reader_dsn)
    allowed = (r"https://[a-z0-9-]+[.]onrender[.]com" if hosted else
               r"https://(?:127\.0\.0\.1|localhost)(?::[0-9]{1,5})?")
    if (not re.fullmatch(allowed, origin)
            or health_params.get("user") != "atlas_health_login"
            or not health_params.get("password") or admin_password == password
            or params.get("user") != READER or not params.get("password")):
        raise ValueError("Invalid local simulation configuration")
    app = FastAPI(openapi_url=None, docs_url=None, redoc_url=None, redirect_slashes=False)
    auth = Auth(audit_sink=PostgresAudit(audit_dsn))
    grant = Grant("meridian", "planner", frozenset([store]))
    auth.provision("planner", password, grant)
    admin = Grant("meridian", "admin", frozenset())
    auth.provision("admin", admin_password, admin)
    calgary = "Calgary AB - DC03"
    north_admin = Grant("northstar", "north_admin", frozenset())
    coordinator = Grant("northstar", "coordinator", frozenset([calgary]))
    if north:
        if not hosted or len({password, admin_password, north[0], north[2]}) != 4:
            raise ValueError("Invalid hosted configuration")
        for dsn, user in ((north[1], "north_summary_login"), (north[3], "north_coord_login")):
            if psycopg.conninfo.conninfo_to_dict(dsn).get("user") != user:
                raise ValueError("Invalid Northstar login")
        auth.provision("north_admin", north[0], north_admin)
        auth.provision("coordinator", north[2], coordinator)
    secret = secrets.token_bytes(32)

    def csrf(token: str) -> str:
        return hmac.digest(secret, token.encode(), "sha256").hex()

    def assigned(db: psycopg.Connection[Any]) -> bool:
        # RLS must still allow the assigned store, including on idle polls.
        return db.execute("""
            SELECT 1 FROM private.stock WHERE tenant='meridian' AND store_id=%s LIMIT 1
        """, (store,)).fetchone() is not None

    @app.exception_handler(RequestValidationError)
    async def invalid(request: Request, error: RequestValidationError) -> Response:
        return denied()

    @app.middleware("http")
    async def guard(request: Request, call_next: Callable[[Request], Awaitable[Response]]) -> Response:
        try:
            if str(request.base_url) != origin + "/" or request.query_params:
                return denied()
            if request.method == "POST":
                if request.headers.get("origin") != origin:
                    return denied()
                if request.url.path in ("/login", "/search", "/investigate", "/health-summary",
                                        "/north/summary", "/north/shipment"):
                    if request.headers.get("content-type", "").split(";")[0] != "application/json":
                        return denied()
                if request.url.path != "/login":
                    token = request.cookies.get(COOKIE, "")
                    proof = request.headers.get("x-csrf-token", "")
                    if not token or not hmac.compare_digest(proof.encode(), csrf(token).encode()):
                        return denied()
            response = await call_next(request)
            for key, value in HEADERS.items():
                response.headers[key] = value
            return response
        except Exception:
            # Never include validation input, data, connection details or driver diagnostics.
            return Response(status_code=503, headers=HEADERS)

    @app.get("/")
    def home() -> Response:
        return Response(Path("/ui/index.html").read_bytes(), media_type="text/html")

    @app.get("/client.js")
    def script() -> Response:
        return Response(Path("/ui/client.js").read_bytes(), media_type="text/javascript")

    @app.post("/login")
    def login(request: Request, credentials: Credentials) -> Response:
        token = auth.login(credentials.name, credentials.password)
        if not token:
            return denied()
        previous = request.cookies.get(COOKIE)
        if previous:
            auth.logout(previous)
        if credentials.name == "planner":
            with reader(reader_dsn) as db:
                if not assigned(db):
                    auth.logout(token)
                    return denied()
        reply = JSONResponse({"csrf": csrf(token)})
        reply.set_cookie(COOKIE, token, secure=True, httponly=True, samesite="strict")
        return reply

    @app.get("/session")
    def session(request: Request) -> Response:
        token = request.cookies.get(COOKIE, "")
        current = auth.resolve(token, refresh=False)
        if north and current in (north_admin, coordinator) and current is not None:
            return JSONResponse({"role": current.role, "csrf": csrf(token)})
        if current == admin:
            with health_reader(health_dsn) as db:
                # Check every column grant without retrieving any summary values.
                db.execute("""
                    SELECT kind, imported_at, rows, missing_stock, missing_snapshot
                    FROM atlas_health.summary LIMIT 0
                """)
            if auth.resolve(token, refresh=False) != admin:
                return denied()
            return JSONResponse({"role": "admin", "csrf": csrf(token)})
        if current != grant:
            return denied()
        with reader(reader_dsn) as db:
            if not assigned(db):
                auth.logout(token)
                return denied()
        if auth.resolve(token, refresh=False) != grant:
            return denied()
        return JSONResponse({"store": store, "csrf": csrf(token)})

    if north:
        summary_dsn, shipment_dsn = north[1], north[3]

        @app.post("/north/summary")
        def north_summary(request: Request, query: SummaryRequest) -> Response:
            token = request.cookies[COOKIE]
            if auth.resolve(token) != north_admin:
                auth.audit(token, "admin", False)
                return denied()
            try:
                with psycopg.connect(summary_dsn, row_factory=dict_row) as db:
                    db.read_only = True
                    rows = db.execute(
                        "SELECT kind, rows, imported_at FROM north.summary ORDER BY kind"
                    ).fetchall()
                expected = {k: v["rows"] for k, v in SOURCES.items() if v["tenant"] == "northstar"}
                valid = len(rows) == 6 and {r["kind"]: r["rows"] for r in rows} == expected
                for item in rows:
                    item["imported_at"] = item["imported_at"].astimezone(timezone.utc).isoformat()
            except Exception:
                auth.audit(token, "admin", False)
                raise
            if not auth.audit(token, "admin", valid):
                return denied()
            return JSONResponse({"rows": rows})

        @app.post("/north/shipment")
        def shipment(request: Request, query: Shipment) -> Response:
            token = request.cookies[COOKIE]
            if auth.resolve(token) != coordinator or "\x00" in query.shipment_id:
                auth.audit(token, "search", False)
                return denied()
            try:
                with psycopg.connect(shipment_dsn, row_factory=dict_row) as db:
                    db.read_only = True
                    row = db.execute("""
                        SELECT shipment_id, origin, destination, shipment_status,
                               shipment_created_at, service_level FROM north.shipment
                        WHERE shipment_id=%s AND origin=%s
                    """, (query.shipment_id, calgary)).fetchone()
            except Exception:
                auth.audit(token, "search", False)
                raise
            valid = row is not None and row["origin"] == calgary and row["shipment_id"] == query.shipment_id
            if not auth.audit(token, "search", valid):
                return denied()
            return JSONResponse({"rows": [row]})

    @app.post("/health-summary")
    def summary(request: Request, query: SummaryRequest) -> Response:
        token = request.cookies[COOKIE]
        if auth.resolve(token) != admin:
            auth.audit(token, "admin", False)
            return denied()
        try:
            rows = health_rows(health_dsn)
        except Exception:
            auth.audit(token, "admin", False)
            raise
        if not auth.audit(token, "admin", bool(rows)):
            return denied()
        return JSONResponse({"rows": rows})

    @app.post("/logout")
    def logout(request: Request) -> Response:
        auth.logout(request.cookies[COOKIE])
        reply = Response(status_code=204)
        reply.delete_cookie(COOKIE, secure=True, httponly=True, samesite="strict")
        return reply

    def read(request: Request, query: Search | Investigation) -> Response:
        token = request.cookies[COOKIE]
        action = "detail" if isinstance(query, Investigation) else "search"
        if (auth.resolve(token) != grant or not permits(grant, action, store)
                or not query.sku.strip() or "\x00" in query.sku):
            auth.audit(token, action, False)
            return denied()
        # Fetch one extra row to detect further pages or an ambiguous comparison.
        limit, offset = (2, query.page - 1) if isinstance(query, Search) else (3, 0)
        try:
            with reader(reader_dsn) as db, db.cursor(row_factory=dict_row) as cur:
                records = cur.execute("""
                    SELECT tenant, store_id, sku_id, system_stock_units, inventory_snapshot_at,
                           source_id, kind, ordinal, sha256, imported_at::text AS imported_at
                    FROM private.stock
                    WHERE tenant='meridian' AND store_id=%s AND sku_id=%s
                    ORDER BY kind, ordinal LIMIT %s OFFSET %s
                """, (store, query.sku, limit, offset)).fetchall()
                # Both views use the six-field Search projection. The private
                # harness's wider detail projection must never reach this UI.
                rows = project(grant, "search", store, query.sku, records)
                if isinstance(query, Investigation):
                    rows = select_observations(query, rows)
                if not assigned(db):
                    auth.logout(token)
                    rows = []
        except Exception:
            auth.audit(token, action, False)
            raise
        if not auth.audit(token, action, bool(rows)):
            return denied()
        count = 2 if isinstance(query, Investigation) and query.compare else 1
        return JSONResponse({"rows": rows[:count], "more": len(rows) > count})

    @app.post("/search")
    def search(request: Request, query: Search) -> Response:
        return read(request, query)

    @app.post("/investigate")
    def investigate(request: Request, query: Investigation) -> Response:
        return read(request, query)

    return app
