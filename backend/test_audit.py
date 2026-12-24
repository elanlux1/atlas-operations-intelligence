import os
import unittest
from pathlib import Path
from secrets import token_urlsafe
from unittest.mock import Mock

import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo

from auth import AuditUnavailable, Auth, Grant, PostgresAudit


class Audit(unittest.TestCase):
    def test_sink_failure_invalidates_access(self) -> None:
        sink = Mock()
        auth = Auth(audit_sink=sink)
        name, password = token_urlsafe(), token_urlsafe()
        auth.provision(name, password, Grant("meridian", "planner", frozenset()))
        token = auth.login(name, password)
        assert token
        sink.side_effect = RuntimeError(password)
        with self.assertRaisesRegex(AuditUnavailable, "^Audit unavailable$"):
            auth.resolve(token)
        sink.side_effect = None
        self.assertIsNone(auth.resolve(token))
        self.assertIsNone(auth.login(name, password))

    def test_writer_requires_explicit_credentials(self) -> None:
        for dsn in ("dbname=atlas_security_test", "user=postgres password=unused",
                    "user=atlas_audit_login"):
            with self.assertRaises(AuditUnavailable):
                PostgresAudit(dsn)

    @unittest.skipUnless(os.getenv("PGDATABASE") == "atlas_security_test",
                         "Requires disposable security database")
    def test_independent_commits(self) -> None:
        with psycopg.connect(autocommit=True) as db:
            self.assertEqual(db.info.dbname, "atlas_security_test")
            migration = Path(__file__).with_name("003_audit.sql")
            secret = token_urlsafe(32)
            dsn = make_conninfo(dbname=db.info.dbname, user=PostgresAudit.LOGIN, password=secret)
            with db.transaction():
                db.execute(migration.read_text())
                db.execute("SET LOCAL log_statement = 'none'")
                db.execute("SET LOCAL log_min_duration_statement = -1")
                db.execute("SET LOCAL log_min_duration_sample = -1")
                db.execute("SET LOCAL log_min_error_statement = 'panic'")
                verifier = db.pgconn.encrypt_password(
                    secret.encode(), PostgresAudit.LOGIN.encode(), b"scram-sha-256"
                ).decode()
                db.execute(sql.SQL("""
                    CREATE ROLE atlas_audit_login LOGIN NOSUPERUSER NOBYPASSRLS
                    NOCREATEDB NOCREATEROLE NOREPLICATION IN ROLE atlas_audit_writer
                    PASSWORD {}
                """).format(sql.Literal(verifier)))
            try:
                auth = Auth(audit_sink=PostgresAudit(dsn))
                name, password = token_urlsafe(), token_urlsafe()
                with db.transaction(force_rollback=True):
                    auth.provision(name, password, Grant("meridian", "planner", frozenset()))
                    token = auth.login(name, password)
                    assert token
                    auth.audit(token, password, True)
                    auth.revoke(name)
                rows = db.execute("SELECT * FROM atlas_audit.events").fetchall()
                self.assertEqual(len(rows), 4)
                self.assertEqual({row[-1] for row in rows},
                                 {event.correlation_id for event in auth.events})
                for value in (name, password, token, secret):
                    self.assertFalse(value in repr(rows))
                with psycopg.connect(dsn, autocommit=True) as writer:
                    self.assertEqual(writer.execute(
                        "SELECT current_user, session_user"
                    ).fetchone(), (PostgresAudit.LOGIN, PostgresAudit.LOGIN))
                    for query in (
                        "SELECT * FROM atlas_audit.events",
                        "UPDATE atlas_audit.events SET allowed = false WHERE false",
                        "DELETE FROM atlas_audit.events WHERE false",
                        "TRUNCATE atlas_audit.events",
                        "SET ROLE postgres",
                    ):
                        with self.subTest(query=query), self.assertRaises(
                            psycopg.errors.InsufficientPrivilege
                        ):
                            writer.execute(query.encode())
                auth.provision(name, password, Grant("meridian", "planner", frozenset()))
                active = auth.login(name, password)
                assert active
                db.execute("REVOKE INSERT ON atlas_audit.events FROM atlas_audit_writer")
                with self.assertRaises(AuditUnavailable):
                    auth.resolve(active)
                db.execute("GRANT INSERT ON atlas_audit.events TO atlas_audit_writer")
                self.assertIsNone(auth.resolve(active))
                self.assertIsNone(auth.login(name, password))
            finally:
                with db.transaction():
                    db.execute("DROP TABLE atlas_audit.events")
                    db.execute("DROP SCHEMA atlas_audit")
                    db.execute("DROP ROLE atlas_audit_login")
                    db.execute("DROP ROLE atlas_audit_writer")
