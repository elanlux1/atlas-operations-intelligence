"""Smoke-test hosted roles without logging responses or credentials."""
import csv
import http.client
import json
import sys
from pathlib import Path

host = sys.argv[1]
assert host == "atlas-meridian.onrender.com"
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
manifest = json.loads(Path("backend/sources.json").read_text())
with open(manifest["shipments"]["path"], encoding="utf-8-sig", newline="") as source:
    shipments = csv.DictReader(source)
    outside = next(r["shipment_id"] for r in shipments if r["origin"] != "Calgary AB - DC03")
    source.seek(0)
    expected = next(r for r in csv.DictReader(source) if r["shipment_id"] == access["shipment_id"])
shipment = {"shipment_id": access["shipment_id"]}
for role in ("planner", "admin", "north_admin", "coordinator"):
    headers["X-CSRF-Token"] = request("/login", {"name": role, "password": access[role]})["csrf"]
    request("/session")
    if role != "north_admin":
        request("/north/summary", {}, 404)
    if role != "coordinator":
        request("/north/shipment", shipment, 404)
    if role == "planner":
        request("/health-summary", {}, 404)
        row = request("/search", query)["rows"][0]
        assert request("/search", dict(query, page=2))["rows"][0] != row
        detail = dict(sku=query["sku"], kind=row["kind"], source_id=row["source_id"], compare=True)
        assert len(request("/investigate", detail)["rows"]) == 2
    elif role == "admin":
        request("/search", query, 404)
        assert len(request("/health-summary", {})["rows"]) == 2
    else:
        request("/search", query, 404)
        request("/investigate", detail, 404)
        request("/health-summary", {}, 404)
        if role == "north_admin":
            rows = request("/north/summary", {})["rows"]
            assert len(rows) == 6 and all(set(r) == {"kind", "rows", "imported_at"} for r in rows)
            assert {r["kind"]: r["rows"] for r in rows} == {
                k: v["rows"] for k, v in manifest.items() if v["tenant"] == "northstar"}
        else:
            request("/north/shipment", {"shipment_id": outside}, 404)
            request("/north/shipment", dict(shipment, origin=expected["origin"]), 404)
            fields = ("shipment_id", "origin", "destination", "shipment_status",
                      "shipment_created_at", "service_level")
            assert request("/north/shipment", shipment)["rows"] == [{k: expected[k] for k in fields}]
    request("/logout", {}, 204)
    request("/session", status=404)
    print(role, "passed")
