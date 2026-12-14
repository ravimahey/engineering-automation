#!/usr/bin/env bash
# Scan trending public Python repos and write the day's lint report.
#
# Usage: scan_trending_python.sh <count> <report_dir>
# Writes: <report_dir>/<date>-trending-python.md
set -euo pipefail

COUNT="${1:-5}"
REPORT_DIR="${2:-reports/linting}"
DIR="$(cd "$(dirname "$0")" && pwd)"
DATE="$(date -u +%F)"
RAW="$(mktemp -d)"
trap 'rm -rf "$RAW"' EXIT

REPOS="$(bash "$DIR/select_trending_python.sh" "$COUNT")"
if [ -z "$REPOS" ]; then
  echo "No repos selected; nothing to scan." >&2
  exit 1
fi

while read -r repo; do
  [ -n "$repo" ] || continue
  bash "$DIR/lint_repo.sh" "$repo" "$RAW"
done <<< "$REPOS"

mkdir -p "$REPORT_DIR"
python3 "$DIR/lint_trending_report.py" "$RAW" "$REPORT_DIR/$DATE-trending-python.md" --date "$DATE"
