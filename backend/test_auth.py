import unittest
from secrets import token_urlsafe

from auth import Auth, Grant


class Authentication(unittest.TestCase):
    def setUp(self) -> None:
        self.now = 0.0
        self.auth = Auth(clock=lambda: self.now)
        self.name = token_urlsafe(16)
        self.password = token_urlsafe(32)
        self.grant = Grant("meridian", "planner", frozenset())
        self.auth.provision(self.name, self.password, self.grant)

    def login(self) -> str:
        token = self.auth.login(self.name, self.password)
        assert token is not None
        return token

    def test_rotation_logout_and_audit(self) -> None:
        self.assertIsNone(self.auth.resolve(""))
        self.assertIsNone(self.auth.principal(token_urlsafe(32)))
        first = self.login()
        second = self.login()
        self.assertNotEqual(first, second)
        self.assertIsNone(self.auth.resolve(first))
        self.assertEqual(self.auth.principal(second), self.name)
        self.auth.audit(second, "search", True)
        event = self.auth.events[-1]
        self.assertTrue(event.allowed)
        self.assertEqual((event.tenant, event.version), ("meridian", 1))
        self.auth.audit(second, self.password, True)
        self.assertFalse(self.auth.events[-1].allowed)
        self.auth.logout(second)
        self.assertIsNone(self.auth.resolve(second))
        for value in (first, second, self.name, self.password):
            self.assertNotIn(value, repr(self.auth.events))

    def test_revoke_and_version(self) -> None:
        token = self.login()
        with self.assertRaises(ValueError):
            self.auth.change_grant(self.name, self.grant)
        revised = Grant("meridian", "planner", frozenset(), version=2)
        self.auth.change_grant(self.name, revised)
        self.assertIsNone(self.auth.resolve(token))
        next_token = self.login()
        self.assertEqual(self.auth.resolve(next_token), revised)
        self.auth.revoke(self.name)
        self.assertIsNone(self.auth.principal(next_token))
        self.assertIsNone(self.auth.login(self.name, self.password))

    def test_session_poll_does_not_extend_idle_timeout(self) -> None:
        token = self.login()
        self.now += self.auth.IDLE - 1
        self.assertEqual(self.auth.resolve(token, refresh=False), self.grant)
        self.now += 1
        self.assertIsNone(self.auth.resolve(token, refresh=False))

    def test_timeout(self) -> None:
        token = self.login()
        self.now += self.auth.IDLE
        self.assertIsNone(self.auth.resolve(token))
        token = self.login()
        start = self.now
        while self.now + self.auth.IDLE / 2 < start + self.auth.LIFETIME:
            self.now += self.auth.IDLE / 2
            self.assertEqual(self.auth.resolve(token), self.grant)
        self.now = start + self.auth.LIFETIME
        self.assertIsNone(self.auth.resolve(token))

    def test_throttle(self) -> None:
        for _ in range(self.auth.LIMIT):
            self.assertIsNone(self.auth.login(self.name, token_urlsafe(32)))
        self.assertIsNone(self.auth.login(self.name, self.password))
        self.assertEqual(self.auth.events[-1].action, "throttle")
        self.now += self.auth.WINDOW
        self.assertEqual(self.auth.resolve(self.login()), self.grant)
