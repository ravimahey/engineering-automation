#!/usr/bin/env python3
"""Build the daily trending-lint report in three formats from ruff output.

Usage:
  python scripts/lint_trending_report.py <raw_dir> <out_dir> --date YYYY-MM-DD

<raw_dir> holds <key>.ruff.json and <key>.name pairs written by lint_repo.sh.
Writes into <out_dir>:
  <date>-trending-python.md    Markdown report
  <date>-trending-python.html  Self-contained HTML report
  <date>-trending-python.json  Machine-readable summary with every issue
Scanning is static only: repos are never installed or executed.
"""
import argparse
import collections
import glob
import html
import json
import os

RULE_NOTE = "ruff 0.17.7, `check --isolated`, default rules"


def load_repos(raw_dir):
    repos = []
    for path in sorted(glob.glob(os.path.join(raw_dir, "*.ruff.json"))):
        base = path[: -len(".ruff.json")]
        with open(base + ".name", encoding="utf-8") as fh:
            name = fh.read().strip()
        with open(path, encoding="utf-8", errors="replace") as fh:
            issues = json.load(fh)
        repos.append({"repo": name, "url": f"https://github.com/{name}", "issues": issues})
    return repos


def summarize(repos):
    out = []
    for r in repos:
        rules = collections.Counter(i["code"] for i in r["issues"])
        files = {i["filename"] for i in r["issues"]}
        out.append({
            "repo": r["repo"],
            "url": r["url"],
            "issue_count": len(r["issues"]),
            "files_affected": len(files),
            "rules": dict(rules.most_common()),
            "issues": [
                {
                    "file": os.path.basename(i["filename"]),
                    "line": i["location"]["row"],
                    "column": i["location"]["column"],
                    "rule": i["code"],
                    "message": i["message"],
                }
                for i in r["issues"]
            ],
        })
    return out


def write_markdown(summary, date, path):
    lines = [
        f"# Trending Python Repos: Lint Report ({date})", "",
        f"Static lint scan ({RULE_NOTE}) of public repos selected from GitHub's "
        "most-starred recently created Python projects. Repos were cloned shallow "
        "and never installed or executed.", "",
        "## Summary", "",
        "| Repo | Issues | Top rules | Files affected |",
        "| :--- | ---: | :--- | ---: |",
    ]
    for s in summary:
        top = ", ".join(f"`{k}` ({v})" for k, v in list(s["rules"].items())[:3]) or "none"
        lines.append(f"| [{s['repo']}]({s['url']}) | {s['issue_count']} | {top} | {s['files_affected']} |")
    lines += ["", "## Details", ""]
    for s in summary:
        lines += [f"### {s['repo']}", ""]
        if not s["issues"]:
            lines += ["No issues found.", ""]
            continue
        lines += ["| File | Line | Rule | Message |", "| :--- | ---: | :--- | :--- |"]
        for i in s["issues"][:200]:
            msg = i["message"].replace("|", "\\|")
            lines.append(f"| `{i['file']}` | {i['line']} | `{i['rule']}` | {msg} |")
        if len(s["issues"]) > 200:
            lines.append(f"\n_{len(s['issues']) - 200} more issues not shown in Markdown; see the JSON report._")
        lines.append("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def write_html(summary, date, path):
    e = html.escape
    rows = "".join(
        f"<tr><td><a href='{e(s['url'])}'>{e(s['repo'])}</a></td><td class='n'>{s['issue_count']}</td>"
        f"<td>{e(', '.join(f'{k} ({v})' for k, v in list(s['rules'].items())[:3]) or 'none')}</td>"
        f"<td class='n'>{s['files_affected']}</td></tr>"
        for s in summary
    )
    sections = []
    for s in summary:
        body = "".join(
            f"<tr><td><code>{e(i['file'])}</code></td><td class='n'>{i['line']}</td>"
            f"<td><code>{e(i['rule'])}</code></td><td>{e(i['message'])}</td></tr>"
            for i in s["issues"][:500]
        ) or "<tr><td colspan='4'>No issues found.</td></tr>"
        more = (f"<p>{len(s['issues']) - 500} more issues in the JSON report.</p>"
                if len(s["issues"]) > 500 else "")
        sections.append(
            f"<h2><a href='{e(s['url'])}'>{e(s['repo'])}</a></h2>"
            "<table><thead><tr><th>File</th><th>Line</th><th>Rule</th><th>Message</th></tr></thead>"
            f"<tbody>{body}</tbody></table>{more}"
        )
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Trending Python Lint Report {e(date)}</title>
<style>
body{{font-family:system-ui,sans-serif;margin:2rem;color:#1f2328}}
table{{border-collapse:collapse;width:100%;margin-bottom:1.5rem;font-size:14px}}
th,td{{border:1px solid #d0d7de;padding:6px 8px;text-align:left;vertical-align:top}}
th{{background:#f6f8fa}} td.n{{text-align:right;white-space:nowrap}}
code{{font-size:13px}}
</style></head><body>
<h1>Trending Python Repos: Lint Report ({e(date)})</h1>
<p>Static lint scan ({e(RULE_NOTE)}). Repos were cloned shallow and never installed or executed.</p>
<h2>Summary</h2>
<table><thead><tr><th>Repo</th><th>Issues</th><th>Top rules</th><th>Files affected</th></tr></thead>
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

    summary = summarize(load_repos(args.raw_dir))
    os.makedirs(args.out_dir, exist_ok=True)
    stem = os.path.join(args.out_dir, f"{args.date}-trending-python")
    write_markdown(summary, args.date, stem + ".md")
    write_html(summary, args.date, stem + ".html")
    with open(stem + ".json", "w", encoding="utf-8") as fh:
        json.dump({"date": args.date, "tool": RULE_NOTE, "repos": summary}, fh, indent=2)
    print("wrote", stem + ".{md,html,json}")


if __name__ == "__main__":
    main()
