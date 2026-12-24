"""Private, single-process local identity harness. No accounts exist at startup."""
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from hashlib import sha256
from secrets import token_hex, token_urlsafe
from threading import RLock
from time import monotonic

import psycopg
from argon2 import PasswordHasher, Type
from argon2.exceptions import InvalidHashError, VerificationError


@dataclass(frozen=True, slots=True)
class Grant:
    tenant: str
    role: str
    stores: frozenset[str]
    version: int = 1

    def __post_init__(self) -> None:
        if (self.tenant not in ("northstar", "meridian") or not self.role.strip()
                or type(self.version) is not int or self.version < 1
                or not isinstance(self.stores, frozenset)
                or any(not store.strip() or store == "*" for store in self.stores)):
            raise ValueError("Invalid local grant")


@dataclass(frozen=True, slots=True)
class Event:
    at: datetime
    actor: str
    tenant: str | None
    version: int | None
    action: str
    allowed: bool
    correlation_id: str


class AuditUnavailable(RuntimeError):
    """Fixed public failure, without driver or connection details."""


class PostgresAudit:
    """One independent commit per event. Use a dedicated writer DSN."""

    LOGIN = "atlas_audit_login"

    def __init__(self, dsn: str) -> None:
        params = psycopg.conninfo.conninfo_to_dict(dsn)
        if params.get("user") != self.LOGIN or not params.get("password"):
            raise AuditUnavailable("Audit unavailable")
        self._dsn = dsn

    def __call__(self, event: Event) -> None:
        with psycopg.connect(self._dsn, connect_timeout=5) as db:
            db.execute("SET LOCAL statement_timeout = '5s'")
            identity = db.execute("""
                SELECT current_user = session_user AND session_user = %s
                    AND NOT (rolsuper OR rolbypassrls OR rolcreaterole
                             OR rolcreatedb OR rolreplication)
                    AND pg_has_role(session_user, 'atlas_audit_writer', 'MEMBER')
                FROM pg_catalog.pg_roles WHERE rolname = session_user
            """, (self.LOGIN,)).fetchone()
            if identity != (True,):
                raise AuditUnavailable("Audit unavailable")
            db.execute("SET LOCAL ROLE atlas_audit_writer")
            db.execute("""
                INSERT INTO atlas_audit.events
                    (at, actor, tenant, version, action, allowed, correlation_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (event.at, event.actor, event.tenant, event.version,
                  event.action, event.allowed, event.correlation_id))


@dataclass(slots=True, repr=False)
class _Account:
    password_hash: str
    grant: Grant
    actor: str = field(default_factory=lambda: token_hex(16))


@dataclass(slots=True, repr=False)
class _Session:
    name: str
    version: int
    created: float
    last_seen: float


class Auth:
    """Offline provisioning with optional durable audit for the private harness."""

    IDLE = 900
    LIFETIME = 28800
    WINDOW = 60
    LIMIT = 5

    def __init__(
        self, clock: Callable[[], float] = monotonic, *,
        audit_sink: Callable[[Event], None] | None = None,
    ) -> None:
        self._audit_sink = audit_sink
        self._clock = clock
        self._lock = RLock()
        self._hasher = PasswordHasher(type=Type.ID)
        self._dummy = self._hasher.hash(token_urlsafe(32))
        self._accounts: dict[str, _Account] = {}
        self._sessions: dict[bytes, _Session] = {}
        self._events: deque[Event] = deque(maxlen=4096)
        # One local budget also bounds attempts against arbitrary unknown names.
        self._failures: deque[float] = deque()

    @property
    def events(self) -> tuple[Event, ...]:
        with self._lock:
            return tuple(self._events)

    def _record(self, account: _Account | None, action: str, allowed: bool) -> None:
        event = Event(
            datetime.now(timezone.utc), account.actor if account else "anonymous",
            account.grant.tenant if account else None,
            account.grant.version if account else None,
            action, allowed, token_hex(16),
        )
        if self._audit_sink is not None:
            try:
                self._audit_sink(event)
            except Exception:
                # A partially applied grant must never survive a failed commit.
                self._sessions.clear()
                self._accounts.clear()
                raise AuditUnavailable("Audit unavailable") from None
        self._events.append(event)

    def provision(self, name: str, password: str, grant: Grant) -> None:
        with self._lock:
            if (not name.strip() or name in self._accounts
                    or not 15 <= len(password) <= 1024 or not password.strip()):
                self._record(None, "provision", False)
                raise ValueError("Invalid local account")
            account = _Account(self._hasher.hash(password), grant)
            self._accounts[name] = account
            self._record(account, "provision", True)

    def _invalidate(self, name: str) -> None:
        self._sessions = {k: v for k, v in self._sessions.items() if v.name != name}

    def change_grant(self, name: str, grant: Grant) -> None:
        with self._lock:
            account = self._accounts.get(name)
            if account is None or grant.version <= account.grant.version:
                self._record(account, "change_grant", False)
                raise ValueError("Invalid grant change")
            self._invalidate(name)
            account.grant = grant
            self._record(account, "change_grant", True)

    def revoke(self, name: str) -> None:
        with self._lock:
            account = self._accounts.pop(name, None)
            self._invalidate(name)
            self._record(account, "revoke", account is not None)

    @staticmethod
    def _key(token: str) -> bytes:
        return sha256(token.encode()).digest()

    def login(self, name: str, password: str) -> str | None:
        with self._lock:
            now = self._clock()
            while self._failures and now - self._failures[0] >= self.WINDOW:
                self._failures.popleft()
            account = self._accounts.get(name)
            if len(self._failures) >= self.LIMIT:
                self._record(account, "throttle", False)
                return None
            encoded = account.password_hash if account else self._dummy
            try:
                valid = len(password) <= 1024 and self._hasher.verify(encoded, password)
            except (VerificationError, InvalidHashError):
                valid = False
            if account is None or not valid:
                self._failures.append(now)
                self._record(account, "login", False)
                return None
            self._invalidate(name)
            token = token_urlsafe(32)
            self._sessions[self._key(token)] = _Session(name, account.grant.version, now, now)
            self._record(account, "login", True)
            return token

    def _current(self, token: str) -> _Account | None:
        if not token or len(token) != 43:
            return None
        key = self._key(token)
        session = self._sessions.get(key)
        if session is None:
            return None
        now = self._clock()
        account = self._accounts.get(session.name)
        if (account is None or session.version != account.grant.version
                or now - session.last_seen >= self.IDLE
                or now - session.created >= self.LIFETIME):
            del self._sessions[key]
            return None
        return account

    def resolve(self, token: str, *, refresh: bool = True) -> Grant | None:
        with self._lock:
            account = self._current(token)
            self._record(account, "authenticate", account is not None)
            if account is None:
                return None
            if refresh:
                self._sessions[self._key(token)].last_seen = self._clock()
            return account.grant

    def logout(self, token: str) -> None:
        with self._lock:
            account = self._current(token)
            if account is not None:
                del self._sessions[self._key(token)]
            self._record(account, "logout", account is not None)

    def audit(self, token: str, action: str, allowed: bool) -> bool:
        with self._lock:
            account = self._current(token)
            if action not in ("search", "detail", "admin"):
                self._record(account, "unsupported", False)
                return False
            decision = account is not None and allowed
            self._record(account, action, decision)
            return decision

    def principal(self, token: str) -> str | None:
        with self._lock:
            account = self._current(token)
            self._record(account, "principal", account is not None)
            if account is None:
                return None
            session = self._sessions[self._key(token)]
            session.last_seen = self._clock()
            return session.name
