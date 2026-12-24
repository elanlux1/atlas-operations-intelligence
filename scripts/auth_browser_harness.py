"""Container-only session test server. No database or operational data."""

import json
import sys
import threading
from contextlib import asynccontextmanager
from pathlib import Path
import uvicorn
from fastapi import Request
from fastapi.responses import HTMLResponse, Response
from auth import Auth, Grant
from private_access import COOKIE, HEADERS, private_app

origin, creds, cert, key = json.loads(input())
Path('/tmp/cert').write_text(cert)
Path('/tmp/key').write_text(key)
now = 0
auth = Auth(clock=lambda: now)
name = creds['name']
auth.provision(name, creds['password'], Grant('meridian', 'planner', frozenset()))
app = private_app(auth, lambda *_: [], origin=origin)

@app.get('/test/page')
def page():
    return HTMLResponse("""
        <title>Atlas session check</title>
        <output id="status">Checking</output>
        <section id="private"></section>
        <script>
          const statusNode = document.getElementById("status");
          const panel = document.getElementById("private");
          let generation = 0;
          function clearSession() {
            generation++;
            panel.replaceChildren();
            delete window.csrf;
            statusNode.textContent = "Checking";
          }
          async function revalidate() {
            clearSession();
            const check = generation;
            let active = false;
            try {
              const response = await fetch("/test/session", {
                cache: "no-store", redirect: "error", signal: AbortSignal.timeout(5000)
              });
              active = response.status === 204;
            } catch {
              // Keep the panel empty on failure.
            }
            if (generation !== check) return;
            statusNode.textContent = active ? "Active" : "Denied";
            if (active) panel.textContent = "Session verified";
          }
          window.addEventListener("pagehide", clearSession);
          window.addEventListener("pageshow", revalidate);
        </script>
    """, headers=HEADERS)


@app.get('/test/away')
def away():
    return HTMLResponse('<title>Atlas session check</title>', headers=HEADERS)

@app.get('/test/session')
def status(request: Request):
    active = auth.resolve(request.cookies.get(COOKIE, ''))
    return Response(status_code=204 if active else 404, headers=HEADERS)

def control():
    global now
    for line in sys.stdin:
        if line.strip() == 'expire':
            now += Auth.IDLE
        elif line.strip() == 'reassign':
            auth.change_grant(name, Grant('meridian', 'planner', frozenset(), version=2))
        elif line.strip() == 'revoke':
            auth.revoke(name)
        print('done', flush=True)

@asynccontextmanager
async def lifespan(app):
    threading.Thread(target=control, daemon=True).start()
    print('ready', flush=True)
    yield

app.router.lifespan_context = lifespan

uvicorn.run(app, host='0.0.0.0', port=8443, ssl_certfile='/tmp/cert',
            ssl_keyfile='/tmp/key', access_log=False, proxy_headers=False)
