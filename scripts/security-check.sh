#!/bin/sh
# Private security tests only. Never reuse the demonstration database.
set -eu
umask 077
cd "$(dirname "$0")/.."
TLS_DIR=$(mktemp -d "$PWD/.atlas-tls.XXXXXXXX")
export TLS_DIR
project="atlas-check-$(openssl rand -hex 8)"
POSTGRES_PASSWORD=$(openssl rand -hex 32)
export POSTGRES_PASSWORD
compose() {
  docker compose -p "$project" -f compose.yaml -f compose.security.yaml "$@"
}
cleanup() {
  status=$?
  trap - EXIT
  compose down || status=1
  rm -f "$TLS_DIR/openssl.cnf" "$TLS_DIR/cert.pem" "$TLS_DIR/key.pem"
  rmdir "$TLS_DIR"
  exit "$status"
}
trap cleanup EXIT
trap 'exit 1' INT TERM
cat > "$TLS_DIR/openssl.cnf" <<'CONFIG'
[req]
distinguished_name = subject
prompt = no
x509_extensions = extensions
[subject]
CN = localhost
[extensions]
subjectAltName = DNS:localhost,IP:127.0.0.1
extendedKeyUsage = serverAuth
CONFIG
openssl req -x509 -newkey rsa:2048 -nodes -days 1 -sha256 -config "$TLS_DIR/openssl.cnf" \
  -out "$TLS_DIR/cert.pem" -keyout "$TLS_DIR/key.pem"
compose --profile offline config -q
# Local iteration uses the working tree. CI exercises the built image itself.
set --
if [ -z "${ATLAS_TEST_IMAGE:-}" ]; then
  set -- -v "$PWD/backend:/app:ro"
fi
compose run --rm -T --pull never --user "$(id -u):$(id -g)" "$@" importer \
  sh -ec 'ruff check . && mypy --strict . && python -m unittest -v'
