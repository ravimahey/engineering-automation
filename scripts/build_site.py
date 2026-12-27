#!/usr/bin/env python3
"""Build the GitHub Pages site (docs/) from the committed reports.

Usage: python scripts/build_site.py
Copies each day's HTML/JSON/Markdown reports into docs/reports/ and writes
docs/index.html with the latest summary of each scan and links to every day.
Raw tool output (reports/*/raw, */security-raw) is not published.
Also publishes the discovery snapshots and trending history (reports/discovery).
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


DISCOVERY_DIR = os.path.join(ROOT, "reports", "discovery")
SNAPSHOT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[^/]+\.json$")
SOURCE_CSS = """
.badge{display:inline-block;padding:2px 8px;border-radius:12px;font-size:12px;font-weight:600}
.badge.trend{background:#dafbe1;color:#116329}
.badge.search{background:#fff8c5;color:#7d4e00}
.notice{border-left:4px solid #d0d7de;padding:.4rem .8rem;margin:.6rem 0;background:#f6f8fa}
.notice.search{border-color:#bf8700;background:#fff8c5}
.notice.bad{border-color:#cf222e;background:#ffebe9}
"""


def copy_discovery():
    dst = os.path.join(DOCS, "reports", "discovery")
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(os.path.join(dst, "history"), exist_ok=True)
    if not os.path.isdir(DISCOVERY_DIR):
        return
    for name in os.listdir(DISCOVERY_DIR):
        path = os.path.join(DISCOVERY_DIR, name)
        if os.path.isfile(path) and SNAPSHOT_RE.match(name):
            shutil.copy2(path, os.path.join(dst, name))
    hist_dir = os.path.join(DISCOVERY_DIR, "history")
    for path in glob.glob(os.path.join(hist_dir, "*.json")):
        shutil.copy2(path, os.path.join(dst, "history", os.path.basename(path)))


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def latest_snapshots():
    """Newest snapshot per (language, period, source)."""
    if not os.path.isdir(DISCOVERY_DIR):
        return []
    latest = {}
    for name in sorted((n for n in os.listdir(DISCOVERY_DIR) if SNAPSHOT_RE.match(n)), reverse=True):
        snap = load_json(os.path.join(DISCOVERY_DIR, name))
        key = (snap["language"], snap.get("trending_period"), snap["source"])
        latest.setdefault(key, snap)
    return list(latest.values())


def load_history(snap):
    path = os.path.join(DISCOVERY_DIR, "history",
                        f"{snap['language']}-{snap.get('trending_period') or 'daily'}.json")
    return load_json(path) if os.path.exists(path) else {"days": []}


def discovery_section(snaps, lint, sec, days):
    if not snaps:
        return "<p>No discovery run yet.</p>"
    e = html.escape
    out = []
    for snap in snaps:
        is_trend = snap["source"] == "github-trending"
        if is_trend:
            head = (f"<span class='badge trend'>Actual GitHub Trending</span> "
                    f"{e(snap['trending_period'])} list, language {e(snap['language'])}, "
                    f"{e(snap['discovery_date'])} UTC")
        else:
            head = ("<span class='badge search'>GitHub Search: NOT trending</span> "
                    f"recently created, most-starred, {e(snap['language'])}, "
                    f"{e(snap['discovery_date'])} UTC")
        out.append(f"<h3>{head}</h3>")
        if snap["status"] != "ok":
            cls = "bad" if snap["status"] == "unavailable" else ""
            out.append(f"<div class='notice {cls}'>Status: <strong>{e(snap['status'])}</strong>. "
                       f"{e(snap.get('error') or 'No repositories were found.')}</div>")
        if not is_trend:
            out.append("<div class='notice search'>These repositories are ranked by star count "
                       "among recent repositories. They are not GitHub's trending list.</div>")
        if not snap["repos"]:
            continue

        hist = load_history(snap) if is_trend else {"days": []}
        today_entry = next((d for d in hist["days"] if d["date"] == snap["discovery_date"]), None)
        new_set = set(today_entry["diff"]["new"]) if today_entry else set()
        diff = today_entry["diff"] if today_entry else None

        same_day = (days.get("linting") or [None])[0] == snap["discovery_date"]
        lint_by = {r["repo"]: r for r in lint["repos"]} if (lint and same_day) else {}
        sec_by = {r["repo"]: r for r in sec["repos"]} if (sec and same_day) else {}

        rows = []
        for r in snap["repos"]:
            name = r["full_name"]
            gain = (f"+{r['stars_gained']:,} {e(r['stars_gained_window'] or '')}"
                    if r.get("stars_gained") is not None else "n/a")
            lint_cell = str(lint_by[name]["issue_count"]) if name in lint_by else "not scanned"
            sec_cell = str(sec_by[name]["total"]) if name in sec_by else "not scanned"
            flag = " <strong>NEW</strong>" if name in new_set else ""
            rows.append(
                f"<tr><td class='n'>{r['rank']}</td>"
                f"<td><a href='{e(r['url'])}'>{e(name)}</a>{flag}<br><small>{e(r.get('description') or '')}</small></td>"
                f"<td>{e(r.get('language') or 'n/a')}</td>"
                f"<td class='n'>{(r['stars'] or 0):,}</td><td class='n'>{(r['forks'] or 0):,}</td>"
                f"<td class='n'>{gain}</td><td class='n'>{lint_cell}</td><td class='n'>{sec_cell}</td></tr>"
            )
        out.append("<table><thead><tr><th>Rank</th><th>Repository</th><th>Language</th>"
                   "<th>Stars</th><th>Forks</th><th>Stars gained</th><th>Lint issues</th>"
                   "<th>Security findings</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>")
        if diff:
            out.append(f"<p>Compared with {e(diff['compared_with'] or 'no earlier day')}: "
                       f"{len(diff['new'])} new, {len(diff['remaining'])} remaining, "
                       f"{len(diff['disappeared'])} disappeared.</p>")
            if diff["disappeared"]:
                out.append("<p>Left the list: " + e(", ".join(diff["disappeared"])) + "</p>")
        if is_trend and hist["days"]:
            hrows = "".join(
                f"<tr><td>{e(d['date'])}</td><td class='n'>{len(d['repos'])}</td>"
                f"<td class='n'>{len(d['diff']['new'])}</td>"
                f"<td class='n'>{len(d['diff']['remaining'])}</td>"
                f"<td class='n'>{len(d['diff']['disappeared'])}</td></tr>"
                for d in sorted(hist["days"], key=lambda x: x["date"], reverse=True)[:14]
            )
            out.append("<details><summary>Trending history (latest 14 days)</summary>"
                       "<table><thead><tr><th>Date</th><th>Listed</th><th>New</th><th>Remaining</th>"
                       "<th>Disappeared</th></tr></thead><tbody>" + hrows + "</tbody></table></details>")
    out.append("<p><small>Raw discovery snapshots: <a href='reports/discovery/'>reports/discovery</a>.</small></p>")
    return "\n".join(out)



def build_index(days):
    lint = latest_json("linting", "trending-python", days)
    sec = latest_json("security", "security-scan", days)
    disc = discovery_section(latest_snapshots(), lint, sec, days)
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
{SOURCE_CSS}
footer{{margin-top:3rem;color:#57606a;font-size:13px}}
</style></head><body>
<h1>Engineering Automation Reports</h1>
<p class="sub">Daily static scans of trending public Python repositories. Latest run: {html.escape(latest)}.</p>
<p class="notice">Scan reports dated 2026-12-14 and earlier were selected by GitHub Search (recently created, most-starred), not GitHub Trending. Later scans use the discovery records in the Trending section.</p>

<section>
<h2>Today's GitHub Trending repositories</h2>
{disc}
</section>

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
    copy_discovery()
    build_index(days)
    print("built", os.path.join(DOCS, "index.html"), {k: len(v) for k, v in days.items()})


if __name__ == "__main__":
    main()
