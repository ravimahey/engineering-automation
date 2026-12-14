#!/usr/bin/env python3
"""Build the daily static security report (Bandit + Semgrep OWASP) in three formats.

Usage:
  python scripts/lint_security_report.py <raw_dir> <out_dir> --date YYYY-MM-DD

<raw_dir> holds <key>.bandit.json, <key>.semgrep.json and <key>.name from
security_repo.sh. Writes into <out_dir>:
  <date>-security-scan.md    Markdown report
  <date>-security-scan.html  Self-contained HTML report
  <date>-security-scan.json  Normalized findings for every repo
Findings are static analysis hints, not confirmed vulnerabilities.
"""
import argparse
import collections
import glob
import html
import json
import os

SEV_RANK = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
SEMGREP_SEV = {"ERROR": "HIGH", "WARNING": "MEDIUM", "INFO": "LOW"}
TOOL_NOTE = "Bandit 1.9.4 (all tests) and Semgrep 1.189.0 with p/owasp-top-ten"


def _load(path):
    if not os.path.exists(path):
        return {"results": []}
    with open(path, encoding="utf-8", errors="replace") as fh:
        return json.load(fh)


def _owasp(meta):
    """Return OWASP labels Semgrep rules attach to themselves, if any."""
    val = (meta or {}).get("owasp")
    if not val:
        return ""
    return "; ".join(val) if isinstance(val, list) else str(val)


def load_repo(raw_dir, base):
    with open(base + ".name", encoding="utf-8") as fh:
        name = fh.read().strip()
    findings = []
    for r in _load(base + ".bandit.json").get("results", []):
        cwe = (r.get("issue_cwe") or {}).get("id")
        findings.append({
            "tool": "bandit",
            "severity": r.get("issue_severity", "LOW").upper(),
            "confidence": r.get("issue_confidence", "").upper(),
            "rule": r.get("test_id", ""),
            "title": r.get("test_name", ""),
            "file": os.path.relpath(r.get("filename", ""), start=".").replace("\\", "/"),
            "line": r.get("line_number", 0),
            "message": r.get("issue_text", ""),
            "cwe": f"CWE-{cwe}" if cwe else "",
            "owasp": "",
        })
    for r in _load(base + ".semgrep.json").get("results", []):
        extra = r.get("extra", {})
        meta = extra.get("metadata", {})
        cwe = meta.get("cwe")
        cwe_txt = cwe[0] if isinstance(cwe, list) and cwe else (cwe or "")
        findings.append({
            "tool": "semgrep",
            "severity": SEMGREP_SEV.get(extra.get("severity", "INFO"), "LOW"),
            "confidence": str(meta.get("confidence", "")).upper(),
            "rule": r.get("check_id", "").split(".")[-1],
            "title": r.get("check_id", ""),
            "file": r.get("path", ""),
            "line": (r.get("start") or {}).get("line", 0),
            "message": extra.get("message", "").strip(),
            "cwe": str(cwe_txt).split(":")[0].strip(),
            "owasp": _owasp(meta),
        })
    findings.sort(key=lambda f: (-SEV_RANK.get(f["severity"], 0), f["file"], f["line"]))
    return {"repo": name, "url": f"https://github.com/{name}", "findings": findings}


def summarize(repos):
    out = []
    for r in repos:
        sev = collections.Counter(f["severity"] for f in r["findings"])
        rules = collections.Counter(f["rule"] for f in r["findings"])
        out.append({
            "repo": r["repo"],
            "url": r["url"],
            "total": len(r["findings"]),
            "by_severity": {k: sev.get(k, 0) for k in ("HIGH", "MEDIUM", "LOW")},
            "top_rules": dict(rules.most_common(5)),
            "findings": r["findings"],
        })
    return out


def write_markdown(summary, date, path):
    lines = [
        f"# Trending Python Repos: Static Security Scan ({date})", "",
        f"Static analysis with {TOOL_NOTE}. Results are hints for review, not confirmed "
        "vulnerabilities. Repos were cloned shallow and never installed or executed.", "",
        "## Summary", "",
        "| Repo | Total | High | Medium | Low | Top rules |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for s in summary:
        top = ", ".join(f"`{k}` ({v})" for k, v in s["top_rules"].items()) or "none"
        bs = s["by_severity"]
        lines.append(f"| [{s['repo']}]({s['url']}) | {s['total']} | {bs['HIGH']} | {bs['MEDIUM']} "
                     f"| {bs['LOW']} | {top} |")
    lines += ["", "## Details", ""]
    for s in summary:
        lines += [f"### {s['repo']}", ""]
        if not s["findings"]:
            lines += ["No findings.", ""]
            continue
        lines += ["| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |",
                  "| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |"]
        for f in s["findings"][:300]:
            msg = f["message"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {f['severity']} | {f['tool']} | `{f['rule']}` | `{f['file']}` | "
                         f"{f['line']} | {f['cwe']} | {f['owasp']} | {msg} |")
        if len(s["findings"]) > 300:
            lines.append(f"\n_{len(s['findings']) - 300} more findings in the JSON report._")
        lines.append("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def write_html(summary, date, path):
    e = html.escape
    rows = "".join(
        f"<tr><td><a href='{e(s['url'])}'>{e(s['repo'])}</a></td><td class='n'>{s['total']}</td>"
        f"<td class='n high'>{s['by_severity']['HIGH']}</td>"
        f"<td class='n med'>{s['by_severity']['MEDIUM']}</td>"
        f"<td class='n'>{s['by_severity']['LOW']}</td>"
        f"<td>{e(', '.join(s['top_rules']) or 'none')}</td></tr>"
        for s in summary
    )
    sections = []
    for s in summary:
        body = "".join(
            f"<tr class='{e(f['severity'].lower())}'><td>{e(f['severity'])}</td><td>{e(f['tool'])}</td>"
            f"<td><code>{e(f['rule'])}</code></td><td><code>{e(f['file'])}</code></td>"
            f"<td class='n'>{f['line']}</td><td>{e(f['cwe'])}</td><td>{e(f['owasp'])}</td>"
            f"<td>{e(f['message'])}</td></tr>"
            for f in s["findings"][:500]
        ) or "<tr><td colspan='8'>No findings.</td></tr>"
        more = (f"<p>{len(s['findings']) - 500} more findings in the JSON report.</p>"
                if len(s["findings"]) > 500 else "")
        sections.append(
            f"<h2><a href='{e(s['url'])}'>{e(s['repo'])}</a></h2>"
            "<table><thead><tr><th>Severity</th><th>Tool</th><th>Rule</th><th>File</th>"
            "<th>Line</th><th>CWE</th><th>OWASP</th><th>Message</th></tr></thead>"
            f"<tbody>{body}</tbody></table>{more}"
        )
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Trending Python Static Security Scan {e(date)}</title>
<style>
body{{font-family:system-ui,sans-serif;margin:2rem;color:#1f2328}}
table{{border-collapse:collapse;width:100%;margin-bottom:1.5rem;font-size:14px}}
th,td{{border:1px solid #d0d7de;padding:6px 8px;text-align:left;vertical-align:top}}
th{{background:#f6f8fa}} td.n{{text-align:right;white-space:nowrap}}
td.high,tr.high td:first-child{{color:#b42318;font-weight:600}}
td.med,tr.medium td:first-child{{color:#b54708;font-weight:600}}
code{{font-size:13px}}
</style></head><body>
<h1>Trending Python Repos: Static Security Scan ({e(date)})</h1>
<p>Static analysis with {e(TOOL_NOTE)}. Results are hints for review, not confirmed vulnerabilities.
Repos were cloned shallow and never installed or executed.</p>
<h2>Summary</h2>
<table><thead><tr><th>Repo</th><th>Total</th><th>High</th><th>Medium</th><th>Low</th><th>Top rules</th></tr></thead>
<tbody>{rows}</tbody></table>
{''.join(sections)}
</body></html>
"""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--date", required=True)
    args = ap.parse_args()

    bases = sorted(p[: -len(".name")] for p in glob.glob(os.path.join(args.raw_dir, "*.name")))
    summary = summarize([load_repo(args.raw_dir, b) for b in bases])
    os.makedirs(args.out_dir, exist_ok=True)
    stem = os.path.join(args.out_dir, f"{args.date}-security-scan")
    write_markdown(summary, args.date, stem + ".md")
    write_html(summary, args.date, stem + ".html")
    with open(stem + ".json", "w", encoding="utf-8") as fh:
        json.dump({"date": args.date, "tools": TOOL_NOTE, "repos": summary}, fh, indent=2)
    print("wrote", stem + ".{md,html,json}")


if __name__ == "__main__":
    main()
