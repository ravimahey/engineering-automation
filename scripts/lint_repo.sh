#!/usr/bin/env bash
# Lint one public repo statically and write ruff JSON plus a name file.
#
# Safety: the repo is shallow-cloned and only read by ruff. Nothing from
# the repo is installed, built, or executed. --isolated ignores the repo's
# own ruff configuration so results use one fixed rule set.
#
# Usage: lint_repo.sh <owner/name> <out_dir>
set -euo pipefail

REPO="$1"
OUT_DIR="$2"
KEY="$(echo "$REPO" | tr '/' '_')"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

mkdir -p "$OUT_DIR"
git clone -q --depth 1 "https://github.com/${REPO}.git" "$WORK/src"

# ruff exits 1 when it finds issues; that is a result, not a failure.
set +e
(cd "$WORK/src" && ruff check --isolated --output-format json .) > "$OUT_DIR/$KEY.ruff.json" 2> "$WORK/ruff.err"
RC=$?
set -e

if [ "$RC" -gt 1 ]; then
  echo "ruff failed for $REPO (exit $RC):" >&2
  cat "$WORK/ruff.err" >&2
  exit 1
fi

echo "$REPO" > "$OUT_DIR/$KEY.name"
echo "$REPO: $(python3 -c 'import json,sys; print(len(json.load(open(sys.argv[1], encoding="utf-8", errors="replace"))))' "$OUT_DIR/$KEY.ruff.json") issues"
