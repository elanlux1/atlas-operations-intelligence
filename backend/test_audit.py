import os
import unittest
from pathlib import Path
from secrets import token_urlsafe
from unittest.mock import Mock

import psycopg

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

    @unittest.skipUnless(os.getenv("PGDATABASE") == "atlas_security_test",
                         "Requires disposable security database")
    def test_independent_commits(self) -> None:
        with psycopg.connect(autocommit=True) as db:
            self.assertEqual(db.info.dbname, "atlas_security_test")
            migration = Path(__file__).with_name("003_audit.sql")
            with db.transaction():
                db.execute(migration.read_text())
            try:
                auth = Auth(audit_sink=PostgresAudit("dbname=atlas_security_test"))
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
                for value in (name, password, token):
                    self.assertFalse(value in repr(rows))
                for query in (
                    "SELECT * FROM atlas_audit.events",
                    "UPDATE atlas_audit.events SET allowed = false WHERE false",
                    "DELETE FROM atlas_audit.events WHERE false",
                    "TRUNCATE atlas_audit.events",
                ):
                    with self.assertRaises(psycopg.errors.InsufficientPrivilege), db.transaction(
                        force_rollback=True
                    ):
                        db.execute("SET LOCAL ROLE atlas_audit_writer")
                        db.execute(query.encode())
                db.execute("REVOKE INSERT ON atlas_audit.events FROM atlas_audit_writer")
                with self.assertRaises(AuditUnavailable):
                    auth.resolve(token)
            finally:
                with db.transaction():
                    db.execute("DROP TABLE atlas_audit.events")
                    db.execute("DROP SCHEMA atlas_audit")
                    db.execute("DROP ROLE atlas_audit_writer")
