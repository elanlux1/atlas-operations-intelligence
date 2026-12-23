"""Single-planner historical simulation. Never mount on the public health application."""
import hmac
import re
import secrets
from collections.abc import Awaitable, Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import psycopg
from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from psycopg.rows import dict_row
from pydantic import BaseModel, ConfigDict, Field

from auth import Auth, Grant, PostgresAudit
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


def create_app(origin: str, store: str, password: str, reader_dsn: str, audit_dsn: str) -> FastAPI:
    params = psycopg.conninfo.conninfo_to_dict(reader_dsn)
    if (not re.fullmatch(r"https://(?:127\.0\.0\.1|localhost)(?::[0-9]{1,5})?", origin)
            or params.get("user") != READER or not params.get("password")):
        raise ValueError("Invalid local simulation configuration")
    app = FastAPI(openapi_url=None, docs_url=None, redoc_url=None, redirect_slashes=False)
    auth = Auth(audit_sink=PostgresAudit(audit_dsn))
    grant = Grant("meridian", "planner", frozenset([store]))
    auth.provision("planner", password, grant)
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
                if request.url.path in ("/login", "/search", "/investigate"):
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
    def login(credentials: Credentials) -> Response:
        token = auth.login(credentials.name, credentials.password)
        if not token:
            return denied()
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
        if auth.resolve(token, refresh=False) != grant:
            return denied()
        with reader(reader_dsn) as db:
            if not assigned(db):
                auth.logout(token)
                return denied()
        if auth.resolve(token, refresh=False) != grant:
            return denied()
        return JSONResponse({"store": store, "csrf": csrf(token)})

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
