"""Probe the exact local release. Never follow redirects or print response bodies."""
import http.client
import json
import sys
import time
from urllib.parse import urlsplit


def probe(url, path, status, check=lambda body: True):
    target = urlsplit(url)
    if target.scheme != "http" or target.hostname != "127.0.0.1" or not target.port:
        raise SystemExit("Expected a loopback port")
    for _ in range(30):
        connection = http.client.HTTPConnection(target.hostname, target.port, timeout=2)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            body = response.read(65536)
            if response.status != status or not check(body):
                raise SystemExit(f"Unexpected response for {path}")
            return
        except (OSError, http.client.RemoteDisconnected):
            time.sleep(0.5)
        finally:
            connection.close()
    raise SystemExit(f"Startup timed out for {path}")


if __name__ == "__main__":
    api, web = sys.argv[1:]
    probe(api, "/health", 200, lambda body: json.loads(body) == {"status": "ok"})
    probe(web, "/", 200, lambda body: b"Data access is disabled" in body)
    for endpoint in (api, web):
        for route in ("/docs", "/openapi.json", "/login", "/detail", "/search", "/admin"):
            probe(endpoint, route, 404)
    print("Loopback health, restricted shell and denied routes verified.")
