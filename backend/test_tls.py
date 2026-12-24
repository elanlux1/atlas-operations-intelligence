"""Loopback-only HTTPS on a random port inside the offline test container."""
import os
import secrets
import socket
import ssl
import threading
import time
import unittest
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import httpx
import uvicorn

from auth import Auth, Grant
from private_access import COOKIE, private_app


@contextmanager
def https_client(auth: Auth, lookup: Callable[[str, str, str, str], list[dict[str, Any]]]
                 ) -> Iterator[tuple[httpx.Client, str]]:
    directory = Path(os.environ["ATLAS_TLS_TEST"])
    cert = str(directory / "cert.pem")
    key = str(directory / "key.pem")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        origin = f"https://127.0.0.1:{sock.getsockname()[1]}"
        app = private_app(auth, lookup, origin=origin)
        config = uvicorn.Config(
            app, ssl_certfile=cert, ssl_keyfile=key, proxy_headers=False,
            access_log=False, log_config=None, server_header=False,
        )
        config.load()
        assert isinstance(config.ssl, ssl.SSLContext)
        config.ssl.minimum_version = ssl.TLSVersion.TLSv1_2
        server = uvicorn.Server(config)
        thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        thread.start()
        try:
            for _ in range(200):
                if server.started or not thread.is_alive():
                    break
                time.sleep(0.025)
            if not server.started:
                raise RuntimeError("Private HTTPS startup failed")
            context = ssl.create_default_context(cafile=cert)
            with httpx.Client(base_url=origin, trust_env=False, verify=context) as client:
                yield client, origin
        finally:
            server.should_exit = True
            thread.join(5)
            if thread.is_alive():
                raise RuntimeError("Private HTTPS shutdown failed")


@unittest.skipUnless(os.getenv("ATLAS_TLS_TEST"), "run scripts/security-check.sh")
class Transport(unittest.TestCase):
    def test_https_session(self) -> None:
        auth = Auth()
        name, password = secrets.token_hex(16), secrets.token_urlsafe(32)
        auth.provision(name, password, Grant("meridian", "planner", frozenset()))
        with https_client(auth, lambda *_: []) as (client, origin):
            with self.assertRaises(httpx.TransportError):
                httpx.get(origin + "/detail", trust_env=False)
            with self.assertRaises(httpx.TransportError):
                httpx.get(origin.replace("https:", "http:") + "/detail", trust_env=False)
            creds = {"name": name, "password": password}
            headers = {"origin": origin}
            self.assertEqual(client.post("/login", json=creds,
                             headers={"origin": "https://localhost"}).status_code, 404)
            result = client.post("/login", json=creds, headers=headers)
            self.assertEqual(result.status_code, 200)
            self.assertEqual(result.headers["cache-control"], "no-store")
            token = client.cookies[COOKIE]
            self.assertIsNotNone(auth.resolve(token))
            self.assertEqual(client.post("/logout", headers=headers).status_code, 404)
            self.assertEqual(client.post("/logout", headers={
                **headers, "x-csrf-token": result.json()["csrf"]
            }).status_code, 204)
            self.assertNotIn(COOKIE, client.cookies)
            self.assertIsNone(auth.resolve(token))
