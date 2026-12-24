"""Verify Meridian Search and ENG-04 against the original observations. Run before PM use (rotates session)."""
import csv
import hashlib
import json
from http.cookies import SimpleCookie

from atlas_chrome import run
from d31 import ORIGIN, PRIVATE, ROOT, STATE, connect, chrome_pin


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def observations(store, sku):
    manifest = json.loads((ROOT / "backend/sources.json").read_text())
    rows, other, assigned = [], {}, {}
    for kind in ("proactive_disruption_stock_shortages", "reactive_disruption_stock_shortages"):
        source = manifest[kind]
        path = ROOT / source["path"]
        require(hashlib.sha256(path.read_bytes()).hexdigest() == source["sha256"], "Source changed")
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if row["store_id"] != store:
                    other[row["sku_id"]] = (kind, row["case_id"])
                    continue
                assigned.setdefault(row["sku_id"], []).append((kind, row["case_id"]))
                if row["sku_id"] == sku:
                    rows.append(dict(store_id=store, sku_id=sku, kind=kind, source_id=row["case_id"],
                                     system_stock_units=row["system_stock_units"] or None,
                                     inventory_snapshot_at=row["inventory_snapshot_at"] or None))
    require(len(rows) == 2, "Expected repeated observation")
    outside = min(other.keys() - assigned.keys())
    single = next(key for key, ids in assigned.items() if len(ids) == 1)
    return rows, (outside, *other[outside]), (single, *assigned[single][0])


def selection(sku, kind, source_id, compare=False):
    return dict(sku=sku, kind=kind, source_id=source_id, compare=compare)


def api(password, store, sku, expected, outside, single):
    other = outside[0]
    headers = {"Origin": ORIGIN, "Content-Type": "application/json"}

    def request(path, body=None, status=200):
        conn = connect()
        try:
            conn.request("GET" if body is None else "POST", path,
                         None if body is None else json.dumps(body), headers)
            reply = conn.getresponse()
            raw = reply.read()
            require(reply.status == status and reply.getheader("Cache-Control") == "no-store",
                    "Unexpected status or caching for " + path)
            if path == "/login" and status == 200:
                cookie = SimpleCookie(reply.getheader("Set-Cookie"))["__Host-atlas-demo"]
                require(cookie["secure"] and cookie["httponly"] and cookie["samesite"] == "strict",
                        "Cookie attributes")
                headers["Cookie"] = cookie.OutputString(attrs=[])
            return json.loads(raw) if raw else None
        finally:
            conn.close()

    query = {"sku": sku, "page": 1}
    detail = selection(sku, expected[0]["kind"], expected[0]["source_id"])
    request("/investigate", detail, 404)
    request("/session", status=404)
    request("/search", query, 404)
    login = request("/login", {"name": "planner", "password": password})
    request("/search", query, 404)
    request("/investigate", detail, 404)
    headers["x-csrf-token"] = login["csrf"]
    require(request("/session")["store"] == store, "Store mismatch")
    for index, row in enumerate(expected, 1):
        require(request("/search", dict(query, page=index)) ==
                {"rows": [row], "more": index < len(expected)}, "Original observation mismatch")
    for body in (dict(query, store=store), dict(query, page=0), dict(query, page=3),
                 dict(query, page=1126), dict(query, sku=other)):
        require(request("/search", body, 404) is None, "Unexpected response body")
    for index, row in enumerate(expected):
        selected = selection(sku, row["kind"], row["source_id"])
        require(request("/investigate", selected) == {"rows": [row], "more": True},
                "Selected observation mismatch")
        require(request("/investigate", dict(selected, compare=True)) ==
                {"rows": [row, expected[1-index]], "more": False}, "Comparison changed evidence")
    require(request("/investigate", selection(*single))["more"] is False, "Unexpected comparison")
    for body in (selection(*outside), selection(*single, compare=True),
                 dict(detail, store=store), dict(detail, sku=single[0]),
                 dict(detail, source_id=outside[2]), dict(detail, compare="true")):
        require(request("/investigate", body, 404) is None, "Invalid investigation exposed data")
    request("/detail", status=404)
    request("/logout", {}, 204)
    request("/search", query, 404)
    request("/investigate", detail, 404)
    print("API verified selection, both comparison orders, singletons and scoped denials.")


def browser(password, sku, expected, other, single):
    def verify(visit, expect, back):
        visit(ORIGIN + "/")
        expect("document.querySelector('#access')?.hidden === false")
        def submit(field, value, button):
            expect("""(() => {
                const input = document.getElementById('%s');
                input.value = %s;
                input.dispatchEvent(new Event('input'));
                document.getElementById('%s').click();
                return true;
            })()""" % (field, json.dumps(value), button), attempts=1)

        def matches(row, index=0):
            shown = {k: v or "Unknown" for k, v in row.items()}
            expect("""(() => {
                const fields = document.querySelectorAll('#results article')[%d]?.querySelectorAll('dd');
                const values = %s;
                return fields?.length === 6 && Object.entries(values).every(([key, value]) =>
                    Array.from(fields).some(el => el.dataset.field === key && el.textContent === value));
            })()""" % (index, json.dumps(shown)))

        def click(control):
            expect("""(() => {
                const button = document.getElementById('%s');
                if (!button || button.disabled || document.hidden) return false;
                button.click();
                return true;
            })()""" % control, attempts=1)

        def limits():
            expect("""Array.from(document.querySelectorAll('#review-limits strong'),
                node => node.textContent).join('|') ===
                'Shortage risk not evaluated|Replacement receipt unknown|Transfer recommendation unavailable'""")

        def compare(index):
            click("investigate")
            expect("document.getElementById('compare') !== null", attempts=100)
            matches(expected[index])
            limits()
            click("compare")
            expect("document.querySelectorAll('#results article').length === 2", attempts=100)
            matches(expected[index])
            matches(expected[1-index], 1)
            limits()
            expect("""!document.querySelector('#summary').hidden &&
                location.pathname === '/' && !location.search && !location.hash &&
                !localStorage.length && !sessionStorage.length""")

        submit("password", password, "login")
        expect("!document.querySelector('#lookup').hidden")
        submit("sku", single, "search")
        expect("document.getElementById('investigate') !== null", attempts=100)
        click("investigate")
        limits()
        expect("!document.getElementById('compare')")
        click("return")
        expect("document.getElementById('investigate') && !document.getElementById('review-limits')")
        submit("sku", other, "search")
        expect("document.querySelector('#status').textContent === 'No accessible matches.'")
        submit("sku", sku, "search")
        matches(expected[0])
        expect("document.getElementById('next').click() === undefined", attempts=1)
        matches(expected[1])
        compare(1)
        click("return")
        expect("""document.activeElement.id === 'investigate' &&
            document.querySelector('#status').textContent.startsWith('Page 2') &&
            document.getElementById('sku').value === %s""" % json.dumps(sku))
        matches(expected[1])
        expect("document.getElementById('previous').click() === undefined", attempts=1)
        matches(expected[0])
        compare(0)
        visit("about:blank")
        back(ORIGIN + "/")
        expect("!document.querySelector('#lookup').hidden && !document.querySelector('#results').childElementCount")
        submit("sku", sku, "search")
        matches(expected[0])
        compare(0)
        expect("document.getElementById('logout').click() === undefined", attempts=1)
        expect("""document.querySelector('#status').textContent === 'Signed out.'
            && !document.querySelector('#results').childElementCount && !document.querySelector('#sku').value
            && !sessionStorage.length && !localStorage.length && !document.cookie""")
        visit("about:blank")
        back(ORIGIN + "/")
        expect("""!document.querySelector('#access').hidden &&
            !document.querySelector('#results').childElementCount && !document.querySelector('#summary').textContent""")
        print("Chrome verified both selected rows, page-two focus, sign-out and Back.")
        # A second login invalidates the first session while rows are on screen.
        submit("password", password, "login")
        expect("!document.querySelector('#lookup').hidden")
        submit("sku", sku, "search")
        matches(expected[0])
        compare(0)
        conn = connect()
        try:
            conn.request("POST", "/login", json.dumps({"name": "planner", "password": password}),
                         {"Origin": ORIGIN, "Content-Type": "application/json"})
            require(conn.getresponse().status == 200, "Session rotation failed")
        finally:
            conn.close()
        expect("""!document.querySelector('#access').hidden && !document.querySelector('#sku').value
            && !document.querySelector('#results').childElementCount
            && !document.querySelector('#store').textContent
            && document.querySelector('#status').textContent === 'Session ended. Sign in again.'""", attempts=200)
        print("Chrome cleared the comparison after access loss.")

    run(verify, [chrome_pin()])


if __name__ == "__main__":
    config = json.loads((PRIVATE / "config.json").read_text())
    store = config["store"]
    sku = (STATE / "access.txt").read_text().split("Exact SKU: ")[1].strip()
    rows, outside, single = observations(store, sku)
    api(config["password"], store, sku, rows, outside, single)
    browser(config["password"], sku, rows, outside[0], single[0])
