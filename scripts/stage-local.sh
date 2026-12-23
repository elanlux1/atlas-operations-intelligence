#!/bin/sh
# Called after CI with immutable Docker image IDs. No database or host mounts.
set -eu
mode=$1
api_image=$2
web_image=$3
case "$mode" in
  --smoke) ;;
  --deploy-local) test -z "${CI:-}" || exit 1 ;;
  *) exit 2 ;;
esac
for image in "$api_image" "$web_image"; do
  test "$(docker image inspect -f '{{.Id}}' "$image")" = "$image"
done
api=
web=
cleanup() {
  status=$?
  trap - EXIT
  for container in "$api" "$web"; do
    if [ -n "$container" ]; then
      docker stop -t 5 "$container" >/dev/null || status=1
    fi
  done
  exit "$status"
}
trap cleanup EXIT
trap 'exit 1' INT TERM
start() {
  docker run --pull never --rm -d --read-only --tmpfs /tmp:rw,noexec,nosuid,size=32m \
    --cap-drop ALL --security-opt no-new-privileges --pids-limit 128 \
    --label atlas.delivery=local -p "127.0.0.1::$2" "$1"
}
endpoint() {
  address=$(docker port "$1" "$2/tcp")
  case "$address" in
    127.0.0.1:*) printf 'http://%s' "$address" ;;
    *) echo "Unexpected port binding" >&2; exit 1 ;;
  esac
}
api=$(start "$api_image" 8000)
web=$(start "$web_image" 5173)
api_url=$(endpoint "$api" 8000)
web_url=$(endpoint "$web" 5173)
python3 scripts/smoke.py "$api_url" "$web_url"
if [ "$mode" = --deploy-local ]; then
  printf 'API %s/health\nWeb %s/\nStop this release with docker stop %s %s\n' \
    "$api_url" "$web_url" "$api" "$web"
  trap - EXIT
fi
