"""Check the closed local shell in an ephemeral macOS Chrome profile."""
import http.client
import json
import os
import select
import subprocess
import tempfile
import time

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HOME = "http://127.0.0.1:5173/"


def verify(send, receive):
    pending = bytearray()
    sequence = 0

    def call(method, params=None, session=None):
        nonlocal sequence
        sequence += 1
        message = dict(id=sequence, method=method, params=params or {})
        if session:
            message["sessionId"] = session
        send.write(json.dumps(message).encode() + b"\0")
        send.flush()
        deadline = time.monotonic() + 15
        while True:
            while 0 not in pending:
                if not select.select([receive], [], [], max(0, deadline - time.monotonic()))[0]:
                    raise TimeoutError(method)
                chunk = os.read(receive.fileno(), 65536)
                if not chunk:
                    raise RuntimeError("Chrome closed the pipe")
                pending.extend(chunk)
            end = pending.index(0)
            reply = json.loads(pending[:end])
            del pending[:end + 1]
            if reply.get("id") == sequence:
                if "error" in reply:
                    raise RuntimeError(method)
                return reply["result"]

    target = call("Target.createTarget", {"url": "about:blank"})["targetId"]
    session = call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]

    def expect(expression):
        for _ in range(50):
            answer = call("Runtime.evaluate", {"expression": expression, "awaitPromise": True,
                                              "returnByValue": True}, session)
            if answer.get("result", {}).get("value") is True:
                return
            time.sleep(0.1)
        raise RuntimeError("Browser check failed: " + expression)

    def visit(url):
        call("Page.navigate", {"url": url}, session)
        expect(f"location.href === '{url}' && document.readyState === 'complete'")

    closed = """document.body.innerText.includes('Data access is disabled')
        && document.querySelectorAll('fieldset[disabled] :disabled').length >= 4
        && !document.querySelector('form, script, table, input:enabled, select:enabled, button:enabled')
        && !document.cookie && !localStorage.length && !sessionStorage.length"""
    visit(HOME)
    expect(closed)
    visit("about:blank")
    expect("!document.querySelector('input,table,form')")
    call("Runtime.evaluate", {"expression": "history.back()"}, session)
    expect("location.href === '" + HOME + "' && document.readyState === 'complete'")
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
    with tempfile.TemporaryDirectory(prefix="atlas-chrome-") as profile:
        # Chrome's debugging pipe uses descriptors 3 and 4. No listening debug port.
        with subprocess.Popen([
            "/bin/sh", "-c", 'exec 3<&0 4>&1; exec "$@" </dev/null >/dev/null',
            "atlas-check", CHROME, "--headless", "--remote-debugging-pipe",
            "--user-data-dir=" + profile, "--disable-background-networking",
            "--disable-sync", "--no-first-run", "--no-default-browser-check",
            "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1", "about:blank",
        ], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as browser:
            try:
                verify(browser.stdin, browser.stdout)
            finally:
                browser.terminate()
                try:
                    browser.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    browser.kill()
