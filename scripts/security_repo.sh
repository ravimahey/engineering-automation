#!/usr/bin/env bash
# Static security scan of one public repo (OWASP-aligned).
#
# Tools:
#   Bandit   - Python security linter (OWASP Top 10 categories map to its tests)
#   Semgrep  - rules from the p/owasp-top-ten registry pack
#
# Safety: the repo is shallow-cloned and only read by these tools.
# Nothing from the repo is installed, built, or executed. Semgrep runs with
# metrics off and only the named rule pack, never repo-supplied config.
#
# Usage: security_repo.sh <owner/name> <out_dir>
set -euo pipefail

REPO="$1"
OUT_DIR="$2"
KEY="$(echo "$REPO" | tr '/' '_')"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

mkdir -p "$OUT_DIR"
# Resolve before cd: the script changes directory into the clone below.
OUT_DIR="$(cd "$OUT_DIR" && pwd)"
git clone -q --depth 1 "https://github.com/${REPO}.git" "$WORK/src"

# Run from inside the repo so reported paths are relative.
cd "$WORK/src"

# Bandit exits 1 when it finds issues; only exit codes above 1 are failures.
set +e
bandit -r . -f json -q -o "$WORK/bandit.json" 2> "$WORK/bandit.err"
RC=$?
set -e
if [ "$RC" -gt 1 ]; then
  echo "bandit failed for $REPO (exit $RC):" >&2
  cat "$WORK/bandit.err" >&2
  exit 1
fi

# Semgrep exits 0 with findings unless --error is given.
semgrep scan --config p/owasp-top-ten --json --metrics=off --quiet \
  --output "$WORK/semgrep.json" . 2> "$WORK/semgrep.err" || {
    echo "semgrep failed for $REPO:" >&2
    cat "$WORK/semgrep.err" >&2
    exit 1
  }

cp "$WORK/bandit.json" "$OUT_DIR/$KEY.bandit.json"
cp "$WORK/semgrep.json" "$OUT_DIR/$KEY.semgrep.json"
echo "$REPO" > "$OUT_DIR/$KEY.name"

python3 - "$OUT_DIR/$KEY.bandit.json" "$OUT_DIR/$KEY.semgrep.json" <<'PY'
import json, sys
b = json.load(open(sys.argv[1], encoding="utf-8"))
s = json.load(open(sys.argv[2], encoding="utf-8"))
print(f"{len(b.get('results', []))} bandit, {len(s.get('results', []))} semgrep findings")
PY
