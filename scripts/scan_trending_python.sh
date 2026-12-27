#!/usr/bin/env bash
# Scan trending public Python repos and write the day's reports.
#
# Usage: scan_trending_python.sh <count> <report_dir> <repos_file>
# repos_file lists owner/name per line, written by trending_discovery.py.
# Nothing is selected here: discovery decides what is trending.
# Writes into <report_dir>:
#   <date>-trending-python.{md,html,json}   reports
#   raw/<date>/<key>.ruff.json, .name       raw ruff output per repo (kept)
set -euo pipefail

COUNT="${1:-5}"
REPORT_DIR="${2:-reports/linting}"
DIR="$(cd "$(dirname "$0")" && pwd)"
DATE="$(date -u +%F)"
RAW="$REPORT_DIR/raw/$DATE"

REPOS_FILE="${3:?usage: <count> <report_dir> <repos_file>}"
if [ ! -f "$REPOS_FILE" ]; then
  echo "Repos file not found: $REPOS_FILE" >&2
  exit 1
fi
REPOS="$(head -n "$COUNT" "$REPOS_FILE")"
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
