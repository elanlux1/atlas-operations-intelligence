"""Smoke-test hosted roles without logging responses or credentials."""
import http.client
import json
import re
import sys
from pathlib import Path

host = sys.argv[1]
assert re.fullmatch(r"[a-z0-9-]+[.]onrender[.]com", host)
origin = "https://" + host
access = dict(line.split("=", 1) for line in
              Path(".secrets/render/access.txt").read_text().splitlines())
headers = {"Host": host, "Origin": origin, "Content-Type": "application/json"}


def request(path, data=None, status=200):
    if sys.argv[2:] == ["--local"]:
        client = http.client.HTTPConnection("127.0.0.1", 18083, timeout=60)
        headers["X-Forwarded-Proto"] = "https"
    else:
        client = http.client.HTTPSConnection(host, timeout=120)
    client.request("GET" if data is None else "POST", path,
                   None if data is None else json.dumps(data), headers)
    response = client.getresponse()
    body = response.read()
    client.close()
    assert response.status == status, (path, response.status)
    if path == "/login":
        cookie = response.getheader("Set-Cookie")
        assert all(flag in cookie.lower() for flag in ("secure", "httponly", "samesite=strict"))
        headers["Cookie"] = cookie.split(";")[0]
    if path in ("/", "/client.js"):
        assert len(body) > 500
    elif body and status == 200:
        return json.loads(body)


request("/")
request("/client.js")
request("/session", status=404)
query = {"sku": access["sku"], "page": 1}
for role in ("planner", "admin"):
    headers["X-CSRF-Token"] = request("/login", {"name": role, "password": access[role]})["csrf"]
    request("/session")
    if role == "planner":
        request("/health-summary", {}, 404)
        row = request("/search", query)["rows"][0]
        assert request("/search", dict(query, page=2))["rows"][0] != row
        detail = dict(sku=query["sku"], kind=row["kind"], source_id=row["source_id"], compare=True)
        assert len(request("/investigate", detail)["rows"]) == 2
    else:
        request("/search", query, 404)
        assert len(request("/health-summary", {})["rows"]) == 2
    request("/logout", {}, 204)
    request("/session", status=404)
    print(role, "passed")
