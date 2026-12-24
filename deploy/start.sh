#!/bin/sh
set -eu
export PGHOST=/var/run/postgresql PGDATABASE=atlas_d31
cluster=$(mktemp -d)
chown postgres "$cluster"
as_db() {
    runuser -u postgres -- env -i PATH="$PATH" PGHOST="$PGHOST" PGDATABASE="$PGDATABASE" PYTHONDONTWRITEBYTECODE=1 "$@"
}
as_db initdb -D "$cluster" --auth-local=peer --auth-host=reject --encoding=UTF8 --locale=C >/dev/null
printf "local all postgres peer\nlocal all all scram-sha-256\n" > "$cluster/pg_hba.conf"
as_db pg_ctl -D "$cluster" -o "-c listen_addresses='' -c shared_buffers=16MB -c max_connections=24 -c log_min_error_statement=panic" -l "$cluster/server.log" -w start
as_db createdb atlas_d31
as_db python seed.py | setpriv --reuid=nobody --regid=nogroup --clear-groups --no-new-privs python hosted.py
