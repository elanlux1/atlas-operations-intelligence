"""Check the closed local shell in an ephemeral macOS Chrome profile."""
import http.client

from atlas_chrome import run

HOME = "http://127.0.0.1:5173/"


def verify(visit, expect, back):
    closed = """document.body.innerText.includes('Data access is disabled')
        && document.querySelectorAll('fieldset[disabled] :disabled').length >= 4
        && !document.querySelector('form, script, table, input:enabled, select:enabled, button:enabled')
        && !document.cookie && !localStorage.length && !sessionStorage.length"""
    visit(HOME)
    expect(closed)
    visit("about:blank")
    expect("!document.querySelector('input,table,form')")
    back(HOME)
    expect(closed)
    print("Chrome verified disabled controls and empty web storage on load and history return.")


if __name__ == "__main__":
    for path in ("/", "/search", "/detail", "/login", "/admin"):
        connection = http.client.HTTPConnection("127.0.0.1", 5173, timeout=5)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            if response.status != (200 if path == "/" else 404):
                raise RuntimeError("Unexpected status for " + path)
            if response.getheader("Cache-Control") != "no-store":
                raise RuntimeError("Missing no-store for " + path)
            if path != "/" and response.read(1):
                raise RuntimeError("Unexpected denial body")
        finally:
            connection.close()
    run(verify)
