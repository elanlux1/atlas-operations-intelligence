"""Private, data-free HTTPS browser test. No grants, source mounts or database."""
import base64
import hashlib
import json
from pathlib import Path
import secrets
import select
import subprocess
import tempfile

from atlas_chrome import run

# Run only inside the disposable container. Control actions use stdin, never HTTP.
SERVER = Path(__file__).with_name("auth_browser_harness.py").read_text()


def check(server, origin, inputs, pin):
    cert, key, credentials = inputs

    def sync(message, expected):
        server.stdin.write(message + "\n")
        server.stdin.flush()
        if not select.select([server.stdout], [], [], 20)[0] or server.stdout.readline().strip() != expected:
            raise RuntimeError("Private session harness unavailable")

    def verify(visit, expect, back):
        page = origin + "/test/page"
        visit(page)
        denied = """fetch('/test/session').then(r => r.status === 404 &&
            r.headers.get('cache-control') === 'no-store')"""
        cleared = """document.querySelector('#status')?.textContent === 'Denied'
            && !document.querySelector('#private').hasChildNodes() && !window.csrf"""
        expect(cleared)
        expect(denied)
        for action in ("logout", "expire", "reassign", "revoke"):
            expect("""(async () => {
                const r = await fetch('/login', {method:'POST',
                    headers:{'Content-Type':'application/json'}, body:JSON.stringify(%s)});
                if (!r.ok) return false;
                await revalidate();
                window.csrf = (await r.json()).csrf;
                return !!window.csrf && !document.cookie &&
                    (await fetch('/test/session')).status === 204 &&
                    (await fetch('/search')).status === 404;
            })()""" % json.dumps(credentials), attempts=1)
            active = """document.querySelector('#status').textContent === 'Active'
                && document.querySelector('#private').textContent === 'Session verified'"""
            expect(active)
            if action == "expire":
                # A valid session must also survive navigation and revalidate.
                visit(origin + "/test/away")
                back(page)
                expect(active)
                expect("!window.csrf")
            if action == "logout":
                expect("""(async () => {
                    const bad = await fetch('/logout', {method:'POST'});
                    const good = await fetch('/logout', {method:'POST',
                        headers:{'x-csrf-token':window.csrf}});
                    await revalidate();
                    return bad.status === 404 && good.status === 204;
                })()""", attempts=1)
                expect(cleared)
            visit(origin + "/test/away")
            if action != "logout":
                sync(action, "done")
            back(page)
            expect(cleared)
            expect(denied, attempts=1)
            expect("!localStorage.length && !sessionStorage.length && !document.cookie")
            visit(origin + "/test/away")
            visit(page)
            expect(cleared)
            expect(denied, attempts=1)
            print("Session denied on Back and fresh navigation after", action)

    sync(json.dumps([origin, credentials, cert, key]), "ready")
    run(verify, ["--ignore-certificate-errors-spki-list=" + pin])


def main():
    with tempfile.TemporaryDirectory() as directory:
        cert, key = Path(directory) / "cert", Path(directory) / "key"
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                        "-days", "1", "-subj", "/CN=127.0.0.1", "-keyout", key,
                        "-out", cert], check=True, stderr=subprocess.DEVNULL)
        public = subprocess.check_output(["openssl", "x509", "-in", cert, "-pubkey", "-noout"])
        der = subprocess.check_output(["openssl", "pkey", "-pubin", "-outform", "DER"], input=public)
        pin = base64.b64encode(hashlib.sha256(der).digest()).decode()
        credentials = (cert.read_text(), key.read_text(),
                       dict(name=secrets.token_hex(16), password=secrets.token_urlsafe(32)))

    container = subprocess.check_output([
        "docker", "run", "--pull=never", "--rm", "-d", "--read-only", "--tmpfs", "/tmp",
        "--cap-drop=ALL", "--security-opt=no-new-privileges", "-p", "127.0.0.1::8443",
        "atlas-auth-browser", "sleep", "180",
    ], text=True).strip()
    server = None
    try:
        address = subprocess.check_output(["docker", "port", container, "8443/tcp"], text=True).strip()
        if not address.startswith("127.0.0.1:"):
            raise RuntimeError("Expected loopback binding")
        server = subprocess.Popen(["docker", "exec", "-i", container, "python", "-c", SERVER],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        try:
            check(server, "https://" + address, credentials, pin)
        finally:
            server.stdin.close()
    finally:
        subprocess.run(["docker", "stop", "-t", "1", container], check=True, stdout=subprocess.DEVNULL)
        if server is not None:
            server.wait(timeout=10)


if __name__ == "__main__":
    main()
