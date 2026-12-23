#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
message=$(mktemp)
trap 'rm -f "$message"' EXIT
check() {
  printf '%s\n' "$2" > "$message"
  if output=$(.githooks/commit-msg "$message" 2>&1); then
    actual=accept
  else
    case "$output" in
      "Atlas commit rejected."*) actual=reject ;;
      *) echo "$output" >&2; exit 1 ;;
    esac
  fi
  if [ "$actual" != "$1" ]; then
    echo "Expected $1 for $2" >&2
    exit 1
  fi
}
check accept 'ENG-00: Enforce task references in commit subjects'
check accept 'ENG-02: Restrict inventory reads to assigned stores'
check accept 'D-27: Document the local implementation boundary'
check reject 'update'
check reject 'ENG-02: '
check reject 'ENG-02: update files'
check reject 'ENG-99999: Change access checks'
check reject 'ENG-02/03: Combine unrelated features'
check reject 'PRD v1.4: Change inventory rules'
echo 'Commit message checks passed.'
