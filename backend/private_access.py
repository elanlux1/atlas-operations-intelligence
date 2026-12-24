"""Private ENG-02 acceptance harness. Never mount on the health application."""
import hmac
import secrets
from collections.abc import Callable
from typing import Any

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from auth import AuditUnavailable, Auth
from permissions import permits, project

ORIGIN = "https://localhost"
COOKIE = "__Host-atlas"
HEADERS = {"Cache-Control": "no-store"}


class Login(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=128)
    password: str = Field(min_length=1, max_length=512)


def private_app(auth: Auth, lookup: Callable[[str, str, str, str], list[dict[str, Any]]],
                *, origin: str = ORIGIN) -> FastAPI:
    if not origin.startswith("https://"):
        raise ValueError("HTTPS required")
    app = FastAPI(openapi_url=None, docs_url=None, redoc_url=None)
    csrf_key = secrets.token_bytes(32)

    def csrf(token: str) -> str:
        return hmac.digest(csrf_key, token.encode(), "sha256").hex()

    def denied() -> Response:
        return Response(status_code=404, headers=HEADERS)

    @app.exception_handler(AuditUnavailable)
    async def audit_failure(request: Request, error: AuditUnavailable) -> Response:
        return denied()

    @app.post("/login")
    async def login(request: Request) -> Response:
        if str(request.base_url) != origin + "/" or request.headers.get("origin") != origin:
            return denied()
        if request.headers.get("content-type") != "application/json" or request.query_params:
            return denied()
        try:
            credentials = Login.model_validate_json(await request.body())
        except ValueError:
            return denied()
        token = auth.login(credentials.name, credentials.password)
        if not token:
            return denied()
        previous = request.cookies.get(COOKIE)
        if previous:
            auth.logout(previous)
        reply = JSONResponse({"csrf": csrf(token)}, headers=HEADERS)
        reply.set_cookie(COOKIE, token, secure=True, httponly=True, samesite="strict")
        return reply

    @app.post("/logout")
    def logout(request: Request) -> Response:
        token = request.cookies.get(COOKIE, "")
        if (str(request.base_url) != origin + "/" or request.headers.get("origin") != origin
                or not token or not hmac.compare_digest(
                    request.headers.get("x-csrf-token", "").encode(), csrf(token).encode()
                )):
            return denied()
        auth.logout(token)
        reply = Response(status_code=204, headers=HEADERS)
        reply.delete_cookie(COOKIE, secure=True, httponly=True, samesite="strict")
        return reply

    @app.get("/{action}")
    def read(action: str, request: Request) -> Response:
        if action not in ("search", "detail", "admin"):
            return denied()
        token = request.cookies.get(COOKIE, "")
        params = request.query_params
        grant = auth.resolve(token)
        principal = auth.principal(token)
        rows = []
        if (str(request.base_url) == origin + "/" and principal and grant
                and len(params.multi_items()) == 2 and set(params) == {"store", "id"}
                and permits(grant, action, params["store"])
                and 0 < len(params["id"]) <= 128 and "\x00" not in params["id"]):
            try:
                records = lookup(principal, action, params["store"], params["id"])
                rows = project(grant, action, params["store"], params["id"], records)
            except Exception:
                # Do not expose driver diagnostics or request values.
                rows = []
            if auth.resolve(token) != grant:
                rows = []
        # A session can expire or be revoked between projection and audit.
        if not auth.audit(token, action, bool(rows)):
            return denied()
        return JSONResponse(rows, headers=HEADERS)

    return app
