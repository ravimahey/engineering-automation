#!/usr/bin/env bash
# Select trending public Python repos for linting.
#
# Trending proxy: most-starred Python repos created in the last N days
# (GitHub has no public trending API). Repos listed in
# scripts/lint_exclude.txt are skipped.
#
# Usage: select_trending_python.sh <count> [days] > repos.txt
# Requires: gh (authenticated via GH_TOKEN or GITHUB_TOKEN).
set -euo pipefail

COUNT="${1:-5}"
DAYS="${2:-30}"
EXCLUDE_FILE="$(dirname "$0")/lint_exclude.txt"
SINCE="$(date -u -d "-${DAYS} days" +%F 2>/dev/null || date -u -v-"${DAYS}"d +%F)"

# Over-fetch so exclusions still leave enough repos.
CANDIDATES="$(gh api -X GET search/repositories \
  -f q="language:python created:>${SINCE} stars:>100" \
  -f sort=stars -f order=desc -f per_page=$((COUNT * 3)) \
  --jq '.items[] | select(.archived | not) | .full_name')"

EXCLUDED=""
if [ -f "$EXCLUDE_FILE" ]; then
  EXCLUDED="$(grep -v '^#' "$EXCLUDE_FILE" | sed 's/[[:space:]]*$//' | grep -v '^$' || true)"
fi

selected=0
while read -r repo; do
  [ -n "$repo" ] || continue
  if printf '%s\n' "$EXCLUDED" | grep -qxF "$repo"; then
    echo "skip (excluded): $repo" >&2
    continue
  fi
  echo "$repo"
  selected=$((selected + 1))
  [ "$selected" -ge "$COUNT" ] && break
done <<< "$CANDIDATES"
