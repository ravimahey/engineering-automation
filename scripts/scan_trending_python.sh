#!/usr/bin/env bash
# Scan trending public Python repos and write the day's reports.
#
# Usage: scan_trending_python.sh <count> <report_dir>
# Writes into <report_dir>:
#   <date>-trending-python.{md,html,json}   reports
#   raw/<date>/<key>.ruff.json, .name       raw ruff output per repo (kept)
set -euo pipefail

COUNT="${1:-5}"
REPORT_DIR="${2:-reports/linting}"
DIR="$(cd "$(dirname "$0")" && pwd)"
DATE="$(date -u +%F)"
RAW="$REPORT_DIR/raw/$DATE"

REPOS="$(bash "$DIR/select_trending_python.sh" "$COUNT")"
if [ -z "$REPOS" ]; then
  echo "No repos selected; nothing to scan." >&2
  exit 1
fi

rm -rf "$RAW"
mkdir -p "$RAW"
while read -r repo; do
  [ -n "$repo" ] || continue
  bash "$DIR/lint_repo.sh" "$repo" "$RAW"
done <<< "$REPOS"

python3 "$DIR/lint_trending_report.py" "$RAW" "$REPORT_DIR" --date "$DATE"
