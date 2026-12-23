#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
docker compose version
POSTGRES_PASSWORD=$(openssl rand -hex 32) docker compose --profile offline config -q
tmp=$(mktemp -d)
trap 'rm -f "$tmp/web" "$tmp/api"; rmdir "$tmp"' EXIT
revision=$(git rev-parse HEAD)
docker build --iidfile "$tmp/web" --label "org.opencontainers.image.revision=$revision" frontend
docker build --iidfile "$tmp/api" --label "org.opencontainers.image.revision=$revision" .
docker image inspect postgres:17-bookworm >/dev/null 2>&1 || docker pull postgres:17-bookworm
export ATLAS_TEST_IMAGE="$(cat "$tmp/api")"
./scripts/security-check.sh
printf 'Verified %s\nAPI %s\nWeb %s\n' "$revision" "$ATLAS_TEST_IMAGE" "$(cat "$tmp/web")"
