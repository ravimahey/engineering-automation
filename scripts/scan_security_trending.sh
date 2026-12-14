#!/usr/bin/env bash
# Run OWASP-aligned static security scans on trending public Python repos.
#
# Usage: scan_security_trending.sh <count> <report_dir>
# Writes into <report_dir>:
#   <date>-security-scan.{md,html,json}   reports
#   security-raw/<date>/                  raw Bandit and Semgrep JSON per repo
set -euo pipefail

COUNT="${1:-5}"
REPORT_DIR="${2:-reports/security}"
DIR="$(cd "$(dirname "$0")" && pwd)"
DATE="$(date -u +%F)"
RAW="$REPORT_DIR/security-raw/$DATE"

REPOS="$(bash "$DIR/select_trending_python.sh" "$COUNT")"
if [ -z "$REPOS" ]; then
  echo "No repos selected; nothing to scan." >&2
  exit 1
fi

rm -rf "$RAW"
mkdir -p "$RAW"
while read -r repo; do
  [ -n "$repo" ] || continue
  bash "$DIR/security_repo.sh" "$repo" "$RAW"
done <<< "$REPOS"

python3 "$DIR/lint_security_report.py" "$RAW" "$REPORT_DIR" --date "$DATE"
