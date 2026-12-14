#!/usr/bin/env python3
"""Build the GitHub Pages site (docs/) from the committed reports.

Usage: python scripts/build_site.py
Copies each day's HTML/JSON/Markdown reports into docs/reports/ and writes
docs/index.html with the latest summary of each scan and links to every day.
Raw tool output (reports/*/raw, */security-raw) is not published.
"""
import glob
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SECTIONS = [
    ("linting", "Trending Python lint scan", "reports/linting", "trending-python"),
    ("security", "Trending Python static security scan (Bandit + Semgrep OWASP)", "reports/security", "security-scan"),
]
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-")


def copy_reports():
    shutil.rmtree(os.path.join(DOCS, "reports"), ignore_errors=True)
    days = {}
    for key, _, src, suffix in SECTIONS:
        dst = os.path.join(DOCS, "reports", key)
        os.makedirs(dst, exist_ok=True)
        for path in sorted(glob.glob(os.path.join(ROOT, src, f"*-{suffix}.*"))):
            name = os.path.basename(path)
            if not name.endswith((".html", ".json", ".md")):
                continue
            shutil.copy2(path, os.path.join(dst, name))
            m = DATE_RE.match(name)
            if m:
                days.setdefault(key, []).append(m.group(1))
        days[key] = sorted(set(days.get(key, [])), reverse=True)
    return days


def latest_json(key, suffix, days):
    if not days.get(key):
        return None
    path = os.path.join(DOCS, "reports", key, f"{days[key][0]}-{suffix}.json")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def lint_table(data):
    e = html.escape
    rows = "".join(
        f"<tr><td><a href='{e(r['url'])}'>{e(r['repo'])}</a></td><td class='n'>{r['issue_count']}</td>"
        f"<td class='n'>{r['files_affected']}</td>"
        f"<td>{e(', '.join(f'{k} ({v})' for k, v in list(r['rules'].items())[:3]) or 'none')}</td></tr>"
        for r in data["repos"]
    )
    return ("<table><thead><tr><th>Repo</th><th>Issues</th><th>Files</th><th>Top rules</th></tr></thead>"
            f"<tbody>{rows}</tbody></table>")


def security_table(data):
    e = html.escape
    rows = "".join(
        f"<tr><td><a href='{e(r['url'])}'>{e(r['repo'])}</a></td><td class='n'>{r['total']}</td>"
        f"<td class='n high'>{r['by_severity']['HIGH']}</td>"
        f"<td class='n med'>{r['by_severity']['MEDIUM']}</td>"
        f"<td class='n'>{r['by_severity']['LOW']}</td>"
        f"<td>{e(', '.join(r['top_rules']) or 'none')}</td></tr>"
        for r in data["repos"]
    )
    return ("<table><thead><tr><th>Repo</th><th>Total</th><th>High</th><th>Medium</th><th>Low</th>"
            f"<th>Top rules</th></tr></thead><tbody>{rows}</tbody></table>")


def day_links(key, dates, stem_suffix):
    if not dates:
        return "<p>No reports yet.</p>"
    items = []
    for d in dates:
        base = f"reports/{key}/{d}-{stem_suffix}"
        items.append(
            f"<li><strong>{html.escape(d)}</strong>: "
            f"<a href='{base}.html'>HTML</a> · <a href='{base}.md'>Markdown</a> · "
            f"<a href='{base}.json'>JSON</a></li>"
        )
    return "<ul>" + "".join(items) + "</ul>"


def build_index(days):
    lint = latest_json("linting", "trending-python", days)
    sec = latest_json("security", "security-scan", days)
    now = sorted({d for v in days.values() for d in v}, reverse=True)
    latest = now[0] if now else "none"
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Engineering Automation Reports</title>
<style>
body{{font-family:system-ui,-apple-system,sans-serif;margin:0 auto;max-width:1100px;padding:2rem;color:#1f2328;line-height:1.5}}
h1{{margin-bottom:.2rem}} .sub{{color:#57606a;margin-top:0}}
table{{border-collapse:collapse;width:100%;margin:.5rem 0 1.5rem;font-size:14px}}
th,td{{border:1px solid #d0d7de;padding:6px 8px;text-align:left;vertical-align:top}}
th{{background:#f6f8fa}} td.n{{text-align:right;white-space:nowrap}}
td.high{{color:#b42318;font-weight:600}} td.med{{color:#b54708;font-weight:600}}
section{{margin-top:2rem}} code{{font-size:13px}}
footer{{margin-top:3rem;color:#57606a;font-size:13px}}
</style></head><body>
<h1>Engineering Automation Reports</h1>
<p class="sub">Daily static scans of trending public Python repositories. Latest run: {html.escape(latest)}.</p>

<section>
<h2>Lint: ruff, isolated default rules</h2>
{lint_table(lint) if lint else '<p>No lint runs yet.</p>'}
<h3>All days</h3>
{day_links('linting', days.get('linting', []), 'trending-python')}
</section>

<section>
<h2>Security: Bandit and Semgrep (p/owasp-top-ten)</h2>
<p>Results are static analysis hints for review, not confirmed vulnerabilities.</p>
{security_table(sec) if sec else '<p>No security runs yet.</p>'}
<h3>All days</h3>
{day_links('security', days.get('security', []), 'security-scan')}
</section>

<section>
<h2>Daily maintenance</h2>
<p>Repository health checks (structure, workflows, secrets, dependencies, tests).
<a href="https://github.com/ravimahey/engineering-automation/blob/main/reports/daily-maintenance.md">Latest maintenance report</a>.</p>
</section>

<footer>Generated by <code>scripts/build_site.py</code> from the committed reports.
Raw scanner output is kept in the repository, not published here.</footer>
</body></html>
"""
    with open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page)


def main():
    os.makedirs(DOCS, exist_ok=True)
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    days = copy_reports()
    build_index(days)
    print("built", os.path.join(DOCS, "index.html"), {k: len(v) for k, v in days.items()})


if __name__ == "__main__":
    main()
