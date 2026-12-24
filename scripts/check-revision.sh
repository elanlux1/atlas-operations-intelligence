#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
./scripts/test-commit-msg.sh
for file in scripts/*.sh; do sh -n "$file"; done
# D-28 applies prospectively, including the first push of this feature branch.
start=54614bb8ffff7e6dde87d49b42f9052ed94a3389
base=${BASE:-}
if [ -z "$base" ] || [ "$base" = 0000000000000000000000000000000000000000 ]; then
  base=$start
  if ! git merge-base --is-ancestor "$base" HEAD 2>/dev/null; then
    base=HEAD^
  fi
fi
git rev-parse --verify "$base^{commit}" >/dev/null
git diff --check "$base"...HEAD
tmp=$(mktemp -d)
trap 'rm -f "$tmp/index" "$tmp/message" "$tmp/revisions"; rmdir "$tmp"' EXIT
git rev-list --no-merges "$base"..HEAD > "$tmp/revisions"
while read -r revision; do
  # Skip history predating the hook when the PR targets an older main.
  if git merge-base --is-ancestor "$revision" "$start" 2>/dev/null; then
    continue
  fi
  echo "Checking $revision"
  git show -s --format=%B "$revision" > "$tmp/message"
  GIT_INDEX_FILE="$tmp/index" git read-tree "$revision"
  GIT_INDEX_FILE="$tmp/index" .githooks/commit-msg "$tmp/message" "$revision^"
done < "$tmp/revisions"
