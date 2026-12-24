"""Start or remove one local, isolated D-31 demonstration."""
import base64
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import ssl
import subprocess
import sys
import tempfile
import time
from http.client import HTTPSConnection

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".secrets" / "d31"
PRIVATE = STATE / "private"
ORIGIN = "https://127.0.0.1:8443"


def docker(*args, capture=False, env=None):
    return subprocess.run(["docker", *args], cwd=ROOT, env=env, check=True,
                          text=True, stdout=subprocess.PIPE if capture else None).stdout


ADMIN = secrets.token_urlsafe(32)


def compose(*args, capture=False):
    project = (STATE / "project").read_text().strip()
    if not project.startswith("atlas-d31-") or len(project) != 26:
        raise ValueError("Invalid project")
    env = dict(os.environ, POSTGRES_PASSWORD=ADMIN,
               D31_DIR=str(STATE), D31_USER=f"{os.getuid()}:{os.getgid()}")
    return docker("compose", "-p", project, "-f", "compose.yaml", "-f", "compose.demo.yaml",
                  "--profile", "offline", *args, env=env, capture=capture)


def stop():
    compose("down")
    shutil.rmtree(STATE)


def connect():
    context = ssl.create_default_context(cafile=str(PRIVATE / "cert.pem"))
    return HTTPSConnection("127.0.0.1", 8443, context=context, timeout=10)


def chrome_pin():
    public = subprocess.check_output(["openssl", "x509", "-in", PRIVATE / "cert.pem", "-pubkey", "-noout"])
    der = subprocess.check_output(["openssl", "pkey", "-pubin", "-outform", "DER"], input=public)
    pin = base64.b64encode(hashlib.sha256(der).digest()).decode()
    return "--ignore-certificate-errors-spki-list=" + pin


def open_demo():
    from atlas_chrome import CHROME
    conn = connect()
    try:
        conn.request("GET", "/")
        if conn.getresponse().status != 200:
            raise RuntimeError("Demo unavailable")
    finally:
        conn.close()
    with tempfile.TemporaryDirectory(prefix="atlas-review-") as profile:
        subprocess.run([CHROME, "--user-data-dir=" + profile, chrome_pin(), "--no-first-run",
                        "--disable-sync", "--disable-background-networking", "--no-default-browser-check",
                        "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1",
                        "--app=" + ORIGIN], check=True)


def start():
    STATE.mkdir(parents=True, exist_ok=False)
    (STATE / "project").write_text("atlas-d31-" + secrets.token_hex(8))
    PRIVATE.mkdir()
    try:
        docker("build", "-q", "--target", "demo", "--output", f"type=local,dest={STATE}/ui",
               "frontend")
        docker("build", "-q", "-t", "atlas-d31-local", ".")
        config = STATE / "openssl.cnf"
        config.write_text("""[req]
distinguished_name=subject
prompt=no
x509_extensions=extensions
[subject]
CN=127.0.0.1
[extensions]
subjectAltName=IP:127.0.0.1
extendedKeyUsage=serverAuth
""")
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days",
                        "1", "-config", config, "-keyout", PRIVATE / "key.pem", "-out",
                        PRIVATE / "cert.pem"], check=True, stderr=subprocess.DEVNULL)
        compose("up", "-d", "--wait", "db")
        # Use the same one-time administrator secret for setup and db creation.
        data = json.loads(compose("run", "--rm", "-T", "--no-deps", "--pull", "never",
                                  "importer", capture=True))
        data["password"] = secrets.token_urlsafe(20)
        sku = data.pop("sku")
        data["admin_password"] = secrets.token_urlsafe(20)
        (PRIVATE / "config.json").write_text(json.dumps(data))
        compose("up", "-d", "--no-deps", "--pull", "never", "planner")
        for _ in range(60):
            conn = connect()
            try:
                conn.request("GET", "/")
                if conn.getresponse().status == 200:
                    break
            except OSError:
                pass
            finally:
                conn.close()
            time.sleep(0.5)
        else:
            raise RuntimeError("Planner HTTPS startup failed")
        (STATE / "access.txt").write_text(
            f"{ORIGIN}\nPlanner password: {data['password']}\nAssigned store: {data['store']}\n"
            f"Administrator password: {data['admin_password']}\n"
            f"Exact SKU: {sku}\n")
        print(f"Ready at {ORIGIN}. Open .secrets/d31/access.txt locally.")
    except BaseException:
        stop()
        raise


if __name__ == "__main__":
    os.umask(0o077)
    endpoint = os.getenv("DOCKER_HOST") or docker("context", "inspect", "--format",
                                                 "{{.Endpoints.docker.Host}}", capture=True)
    if not endpoint.startswith("unix://") or (ROOT / ".secrets").is_symlink() or STATE.is_symlink():
        raise SystemExit("Local Docker and private local directory required")
    if sys.argv[1:] == ["start"]:
        start()
    elif sys.argv[1:] == ["open"]:
        open_demo()
    elif sys.argv[1:] == ["stop"]:
        stop()
    else:
        raise SystemExit("Use start, open or stop")
