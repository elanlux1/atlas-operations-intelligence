"""Entrypoint for the isolated historical planner. Never mounted on main."""
import json
from pathlib import Path

import uvicorn
from psycopg.conninfo import make_conninfo

from demo import create_app


def main() -> None:
    config = json.loads(Path("/private/config.json").read_text())

    def dsn(user: str, password: str) -> str:
        return make_conninfo(host="db", dbname="atlas_d31", user=user, password=password,
                             connect_timeout=5)

    app = create_app(
        "https://127.0.0.1:8443", config["store"], config["password"],
        dsn("atlas_login_test", config["reader_password"]),
        dsn("atlas_audit_login", config["audit_password"]),
        config["admin_password"], dsn("atlas_health_login", config["health_password"]),
    )
    uvicorn.run(app, host="0.0.0.0", port=8443, ssl_certfile="/private/cert.pem",
                ssl_keyfile="/private/key.pem", access_log=False, proxy_headers=False,
                server_header=False, log_config=None, log_level="critical")


if __name__ == "__main__":
    main()
