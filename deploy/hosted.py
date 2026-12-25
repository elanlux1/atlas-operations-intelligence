import json
import os
import sys

from pathlib import Path

import uvicorn
from fastapi import HTTPException
from fastapi.responses import HTMLResponse
from psycopg.conninfo import make_conninfo

from demo import create_app

config = json.load(sys.stdin)


def dsn(user, field):
    return make_conninfo(host=os.environ["PGHOST"], dbname="atlas_d31", user=user,
                         password=config[field], connect_timeout=5)


app = create_app(
    os.environ["RENDER_EXTERNAL_URL"], config["store"], os.environ.pop("PLANNER_PASSWORD"),
    dsn("atlas_login_test", "reader_password"), dsn("atlas_audit_login", "audit_password"),
    os.environ.pop("ADMIN_PASSWORD"), dsn("atlas_health_login", "health_password"), hosted=True,
    north=(os.environ.pop("NORTH_ADMIN_PASSWORD"), dsn("north_summary_login", "north_summary"),
           os.environ.pop("COORDINATOR_PASSWORD"), dsn("north_coord_login", "north_coordinator")),
)


@app.get("/guest", response_class=HTMLResponse)
def guest() -> str:
    return Path(__file__).with_name("guest.html").read_text(encoding="utf-8")


GUEST_CASES = frozenset(f"{prefix}{i:02}" for prefix in "NM" for i in range(1, 11))


@app.get("/guest/{code}", response_class=HTMLResponse)
def investigation_page(code: str) -> str:
    if code not in GUEST_CASES:
        raise HTTPException(status_code=404)
    return (Path("/ui/guest") / f"{code}.html").read_text(encoding="utf-8")


uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "10000")),
            proxy_headers=True, forwarded_allow_ips="*", access_log=False,
            server_header=False, log_config=None, log_level="critical")
