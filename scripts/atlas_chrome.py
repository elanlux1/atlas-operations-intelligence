"""Run local checks in an ephemeral macOS Chrome profile."""
import json
import os
import select
import subprocess
import tempfile
import time

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def run(check, extra_args=()):
    with tempfile.TemporaryDirectory(prefix="atlas-chrome-") as profile:
        # Chrome's debugging pipe uses descriptors 3 and 4. No listening debug port.
        with subprocess.Popen([
            "/bin/sh", "-c", 'exec 3<&0 4>&1; exec "$@" </dev/null >/dev/null',
            "atlas-check", CHROME, "--headless", "--remote-debugging-pipe",
            "--user-data-dir=" + profile, "--disable-background-networking",
            "--disable-sync", "--disable-default-apps", "--no-first-run", "--no-default-browser-check",
            "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1", *extra_args, "about:blank",
        ], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as browser:
            try:
                drive(browser.stdin, browser.stdout, check)
            finally:
                browser.terminate()
                try:
                    browser.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    browser.kill()



def drive(send, receive, check):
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

    # Keep the active test page in the foreground on headless macOS.
    call("Emulation.setFocusEmulationEnabled", {"enabled": True}, session)

    def expect(expression, attempts=50):
        for _ in range(attempts):
            answer = call("Runtime.evaluate", {"expression": expression, "awaitPromise": True,
                                              "returnByValue": True}, session)
            if answer.get("result", {}).get("value") is True:
                return
            time.sleep(0.1)
        raise RuntimeError("Browser assertion failed")

    def visit(url):
        call("Page.navigate", {"url": url}, session)
        expect(f"location.href === '{url}' && document.readyState === 'complete'")

    def back(url):
        call("Runtime.evaluate", {"expression": "history.back()"}, session)
        expect(f"location.href === '{url}' && document.readyState === 'complete'")

    check(visit, expect, back)
