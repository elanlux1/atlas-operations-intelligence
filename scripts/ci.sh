#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
mode=--smoke
revision=$(git rev-parse HEAD)
if [ "$#" -gt 0 ]; then
  if [ "$#" -ne 2 ] || [ "$1" != --deploy-local ] || [ "$2" != "$revision" ] ||
     [ -n "${CI:-}" ] || [ -n "$(git status --porcelain)" ]; then
    echo "Local delivery requires a clean checkout and --deploy-local <reviewed full HEAD SHA>." >&2
    exit 2
  fi
  mode=--deploy-local
  ./scripts/check-revision.sh
fi
# Refuse remote Docker endpoints, including remote contexts.
endpoint=${DOCKER_HOST:-$(docker context inspect --format '{{.Endpoints.docker.Host}}')}
case "$endpoint" in
  unix://*) ;;
  *) echo "Use a local Docker socket" >&2; exit 1 ;;
esac
docker compose version
POSTGRES_PASSWORD=$(openssl rand -hex 32) docker compose --profile offline config -q
tmp=$(mktemp -d)
trap 'rm -f "$tmp/web" "$tmp/api"; rmdir "$tmp"' EXIT
docker build --iidfile "$tmp/web" --label "org.opencontainers.image.revision=$revision" frontend
docker build --iidfile "$tmp/api" --label "org.opencontainers.image.revision=$revision" .
docker image inspect postgres:17-bookworm >/dev/null 2>&1 || docker pull postgres:17-bookworm
export ATLAS_TEST_IMAGE="$(cat "$tmp/api")"
./scripts/security-check.sh
printf 'Verified %s\nAPI %s\nWeb %s\n' "$revision" "$ATLAS_TEST_IMAGE" "$(cat "$tmp/web")"

if [ "$mode" = --deploy-local ]; then
  test "$revision" = "$(git rev-parse HEAD)"
  test -z "$(git status --porcelain)"
fi
./scripts/stage-local.sh "$mode" "$ATLAS_TEST_IMAGE" "$(cat "$tmp/web")"
