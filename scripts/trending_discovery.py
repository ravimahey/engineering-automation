#!/usr/bin/env python3
"""TrendSentry discovery: find repositories trending on GitHub for a period.

Sources
  github-trending  Parses https://github.com/trending/<language>?since=<period>.
                   GitHub publishes no official API for this page. This source
                   runs only when config/discovery.json sets
                   trending_html.enabled to true.
  github-search    Recently created, most-starred repositories from the GitHub
                   search API. These are NOT trending repositories and are
                   labelled that way everywhere.

Rules
  * A source that cannot be read is reported as "unavailable". The script never
    substitutes search results for trending results.
  * Trending history is recorded only for successful trending snapshots.
  * Repositories are cloned and read by the scanners, never installed or run.

Outputs (under --out, default reports/discovery)
  <date>-<language>-<period>-<source>.json   snapshot with metadata for each repository
  today.repos                       owner/name per line, read by the scanners
  history/<language>-<period>.json  day-by-day trending history (trending only)
"""

from __future__ import annotations

import argparse
import datetime as dt
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional

SCHEMA = "trendsentry.discovery.v1"
PERIODS = ("daily", "weekly", "monthly")
SOURCES = ("trending", "search")
SOURCE_KEYS = {"trending": "github-trending", "search": "github-search"}
SOURCE_LABELS = {
    "github-trending": "GitHub Trending (actual trending list)",
    "github-search": "GitHub Search (not trending)",
}
TRENDING_BASE = "https://github.com/trending"
TRENDING_MARKER = "TRENDING_REPOSITORIES_PAGE"
SEARCH_WINDOW_DAYS = 30
MAX_RETRY_AFTER = 60

Runner = Callable[[List[str]], Dict[str, Any]]


class SourceUnavailable(Exception):
    """The source could not be read. Trending results must not be faked."""


class ParseError(Exception):
    """The trending page no longer has the expected layout."""


# ---------------------------------------------------------------- trending URL

def trending_url(language: str, period: str) -> str:
    if period not in PERIODS:
        raise ValueError(f"period must be one of {PERIODS}, got {period!r}")
    path = f"/{urllib.parse.quote(language)}" if language else ""
    return f"{TRENDING_BASE}{path}?since={period}"


# --------------------------------------------------------------------- parsing

_ARTICLE = re.compile(r'<article class="Box-row">(.*?)</article>', re.S)
_NAME = re.compile(r'<h2[^>]*>.*?href="/([^"/\s]+/[^"/\s]+)"', re.S)
_DESC = re.compile(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', re.S)
_LANG = re.compile(r'itemprop="programmingLanguage">([^<]+)<')
_GAIN = re.compile(r"([\d,]+)\s+stars\s+(today|this week|this month)")
_GAIN_WINDOW = {"today": "daily", "this week": "weekly", "this month": "monthly"}


def _count(text: str) -> int:
    return int(text.replace(",", ""))


def _link_count(block: str, name: str, suffix: str) -> Optional[int]:
    pattern = (
        rf'href="/{re.escape(name)}/{suffix}"[^>]*>.*?</svg>\s*([\d,]+)\s*</a>'
    )
    match = re.search(pattern, block, re.S)
    return _count(match.group(1)) if match else None


def parse_trending_html(text: str) -> List[Dict[str, Any]]:
    """Return trending rows in page order. Rank is the 1-based position.

    Raises ParseError when the page is not a trending page at all. A
    recognised page with zero rows returns an empty list.
    """
    blocks = _ARTICLE.findall(text)
    if not blocks:
        if TRENDING_MARKER in text:
            return []
        raise ParseError("page is not a recognised GitHub trending page")

    rows: List[Dict[str, Any]] = []
    for index, block in enumerate(blocks, start=1):
        name_match = _NAME.search(block)
        if not name_match:
            raise ParseError(f"row {index} has no repository name")
        name = name_match.group(1)

        desc_match = _DESC.search(block)
        description = (
            htmlmod.unescape(re.sub(r"\s+", " ", desc_match.group(1))).strip()
            if desc_match
            else ""
        )
        lang_match = _LANG.search(block)
        gain_match = _GAIN.search(block)
        stars = _link_count(block, name, "stargazers")
        forks = _link_count(block, name, "forks")
        if stars is None:
            raise ParseError(f"row {index} ({name}) has no star count")

        rows.append(
            {
                "rank": index,
                "full_name": name,
                "url": f"https://github.com/{name}",
                "description": description,
                "language": lang_match.group(1).strip() if lang_match else None,
                "stars": stars,
                "forks": forks,
                "stars_gained": _count(gain_match.group(1)) if gain_match else None,
                "stars_gained_window": (
                    _GAIN_WINDOW[gain_match.group(2)] if gain_match else None
                ),
            }
        )
    return rows


# ---------------------------------------------------------------------- fetch

def fetch_html(
    url: str,
    user_agent: str,
    timeout: float = 20.0,
    max_retries: int = 3,
    opener: Callable[..., Any] = urllib.request.urlopen,
    sleep: Callable[[float], None] = time.sleep,
) -> str:
    """GET a page with a timeout and bounded retries.

    Retries 429 and 5xx responses and network errors, honouring Retry-After
    up to MAX_RETRY_AFTER seconds. Other HTTP errors fail immediately.
    """
    request = urllib.request.Request(
        url, headers={"User-Agent": user_agent, "Accept": "text/html"}
    )
    last_error = "no attempt made"
    for attempt in range(max_retries + 1):
        try:
            with opener(request, timeout=timeout) as response:
                return response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            last_error = f"HTTP {exc.code}"
            if exc.code == 429 or exc.code >= 500:
                retry_after = exc.headers.get("Retry-After") if exc.headers else None
                delay = min(float(retry_after or 2 ** attempt), MAX_RETRY_AFTER)
            else:
                raise SourceUnavailable(f"{url} returned {last_error}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = f"network error: {exc}"
            delay = min(2 ** attempt, MAX_RETRY_AFTER)
        if attempt < max_retries:
            sleep(delay)
    raise SourceUnavailable(f"{url} failed after {max_retries + 1} attempts ({last_error})")


# ------------------------------------------------------------------ GitHub API

def gh_api(path: str, runner: Optional[Runner] = None) -> Dict[str, Any]:
    """Call the GitHub REST API through the gh CLI and return parsed JSON.

    Retries once after a short wait when the response looks like a rate limit.
    """
    attempts = 3
    for attempt in range(attempts):
        if runner is not None:
            return runner(["gh", "api", path])
        proc = subprocess.run(
            ["gh", "api", path], capture_output=True, text=True, timeout=60
        )
        if proc.returncode == 0:
            return json.loads(proc.stdout)
        stderr = (proc.stderr or "").lower()
        if ("rate limit" in stderr or "429" in stderr) and attempt < attempts - 1:
            time.sleep(60)
            continue
        raise RuntimeError(f"gh api {path} failed: {proc.stderr.strip()[:200]}")
    raise RuntimeError(f"gh api {path} failed after retries")


def enrich(records: Iterable[Dict[str, Any]], runner: Optional[Runner] = None) -> None:
    """Add created_at, updated_at and description from the REST API.

    A failed lookup leaves the field null and records metadata_error. It does
    not drop the repository.
    """
    for rec in records:
        try:
            data = gh_api(f"repos/{rec['full_name']}", runner)
            rec["created_at"] = data.get("created_at")
            rec["updated_at"] = data.get("updated_at")
            if not rec.get("description"):
                rec["description"] = data.get("description") or ""
            if not rec.get("language"):
                rec["language"] = data.get("language")
            rec["metadata_error"] = None
        except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as exc:
            rec.setdefault("created_at", None)
            rec.setdefault("updated_at", None)
            rec["metadata_error"] = str(exc)[:200]


# ------------------------------------------------------------------- selection

def read_excludes(path: Optional[Path]) -> set:
    if not path or not path.exists():
        return set()
    lines = path.read_text(encoding="utf-8").splitlines()
    return {ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith("#")}


def select_trending(
    rows: List[Dict[str, Any]],
    language: str,
    excludes: set,
    count: int,
) -> Dict[str, Any]:
    """Apply the language and exclusion filters, then keep the first `count`.

    Ranks are kept as GitHub listed them, so they remain true trending ranks.
    """
    kept: List[Dict[str, Any]] = []
    excluded: List[str] = []
    wrong_language: List[str] = []
    for row in rows:
        if row["full_name"] in excludes:
            excluded.append(row["full_name"])
            continue
        if language and row.get("language") and row["language"].lower() != language.lower():
            wrong_language.append(row["full_name"])
            continue
        kept.append(row)
    return {
        "candidates_seen": len(rows),
        "excluded": excluded,
        "wrong_language": wrong_language,
        "repos": kept[:count],
    }


def search_candidates(
    language: str, count: int, today: dt.date, runner: Optional[Runner] = None
) -> List[Dict[str, Any]]:
    """Recently created, most-starred repositories. NOT trending."""
    since = (today - dt.timedelta(days=SEARCH_WINDOW_DAYS)).isoformat()
    query = f"language:{language} created:>{since} stars:>100 archived:false"
    per_page = min(max(count * 3, 10), 100)
    path = (
        "search/repositories?"
        + urllib.parse.urlencode(
            {"q": query, "sort": "stars", "order": "desc", "per_page": per_page}
        )
    )
    data = gh_api(path, runner)
    rows = []
    for rank, item in enumerate(data.get("items", []), start=1):
        if item.get("archived"):
            continue
        rows.append(
            {
                "rank": rank,
                "full_name": item["full_name"],
                "url": item["html_url"],
                "description": item.get("description") or "",
                "language": item.get("language"),
                "stars": item.get("stargazers_count"),
                "forks": item.get("forks_count"),
                "created_at": item.get("created_at"),
                "updated_at": item.get("updated_at"),
                "metadata_error": None,
            }
        )
    return rows


# ---------------------------------------------------------------- snapshot

def make_record(
    rec: Dict[str, Any], date: str, period: Optional[str], source_key: str
) -> Dict[str, Any]:
    out = {
        "rank": rec.get("rank"),
        "full_name": rec["full_name"],
        "url": rec["url"],
        "description": rec.get("description") or "",
        "language": rec.get("language"),
        "stars": rec.get("stars"),
        "forks": rec.get("forks"),
        "created_at": rec.get("created_at"),
        "updated_at": rec.get("updated_at"),
        "trending_period": period,
        "discovery_date": date,
        "discovery_source": source_key,
        "source_label": SOURCE_LABELS[source_key],
        "stars_gained": rec.get("stars_gained"),
        "stars_gained_window": rec.get("stars_gained_window"),
        "metadata_error": rec.get("metadata_error"),
    }
    return out


def build_snapshot(
    *,
    date: str,
    language: str,
    period: str,
    source: str,
    status: str,
    error: Optional[str],
    requested: int,
    repos: List[Dict[str, Any]],
    extra: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    source_key = SOURCE_KEYS[source]
    snapshot = {
        "schema": SCHEMA,
        "discovery_date": date,
        "timezone": "UTC",
        "language": language or "all",
        "trending_period": period if source == "trending" else None,
        "source": source_key,
        "source_label": SOURCE_LABELS[source_key],
        "status": status,
        "error": error,
        "requested_count": requested,
        "repos": [
            make_record(r, date, period if source == "trending" else None, source_key)
            for r in repos
        ],
    }
    if extra:
        snapshot.update(extra)
    return snapshot


# ----------------------------------------------------------------- history

def update_history(history: Dict[str, Any], snapshot: Dict[str, Any]) -> Dict[str, Any]:
    """Record one day's trending list and diff it against the previous day.

    Only successful trending snapshots with repositories are recorded. Running
    the same date twice replaces that day's entry, so the history is idempotent.
    """
    if snapshot["source"] != "github-trending" or snapshot["status"] != "ok":
        return history
    if not snapshot["repos"]:
        return history

    date = snapshot["discovery_date"]
    today = {r["full_name"]: r for r in snapshot["repos"]}
    days = [d for d in history.get("days", []) if d["date"] != date]
    # previous day = the latest recorded day before this one
    earlier = [d for d in days if d["date"] < date]
    prev = max(earlier, key=lambda d: d["date"]) if earlier else None

    entry_repos = [
        {
            "full_name": r["full_name"],
            "rank": r["rank"],
            "stars": r["stars"],
            "stars_gained": r["stars_gained"],
            "stars_gained_window": r["stars_gained_window"],
        }
        for r in snapshot["repos"]
    ]

    if prev is None:
        diff = {
            "compared_with": None,
            "new": sorted(today),
            "remaining": [],
            "disappeared": [],
            "rank_changes": {},
        }
    else:
        prev_by_name = {r["full_name"]: r for r in prev["repos"]}
        remaining = sorted(set(today) & set(prev_by_name))
        diff = {
            "compared_with": prev["date"],
            "new": sorted(set(today) - set(prev_by_name)),
            "remaining": remaining,
            "disappeared": sorted(set(prev_by_name) - set(today)),
            # positive means the repository moved up the list
            "rank_changes": {
                name: prev_by_name[name]["rank"] - today[name]["rank"]
                for name in remaining
            },
        }

    days.append({"date": date, "repos": entry_repos, "diff": diff})
    days.sort(key=lambda d: d["date"])
    history["days"] = days
    history["language"] = snapshot["language"]
    history["trending_period"] = snapshot["trending_period"]
    return history


# ------------------------------------------------------------------- driver

def load_config(path: Optional[Path]) -> Dict[str, Any]:
    if not path or not path.exists():
        return {"trending_html": {"enabled": False}}
    return json.loads(path.read_text(encoding="utf-8"))


def run_discovery(
    *,
    source: str,
    language: str,
    period: str,
    count: int,
    date: str,
    config: Dict[str, Any],
    excludes: set,
    fetch: Optional[Callable[[str], str]] = None,
    runner: Optional[Runner] = None,
) -> Dict[str, Any]:
    """Build one snapshot. Pure except for the injected fetch and runner."""
    user_agent = config.get(
        "user_agent",
        "TrendSentry/1.0 (+https://github.com/ravimahey/engineering-automation)",
    )
    timeout = float(config.get("timeout_seconds", 20))
    retries = int(config.get("max_retries", 3))

    if source == "trending":
        if not config.get("trending_html", {}).get("enabled", False):
            return build_snapshot(
                date=date, language=language, period=period, source=source,
                status="disabled", requested=count, repos=[],
                error="GitHub Trending scraping is disabled in config/discovery.json",
            )
        url = trending_url(language, period)
        try:
            text = fetch(url) if fetch else fetch_html(
                url, user_agent, timeout=timeout, max_retries=retries
            )
            rows = parse_trending_html(text)
        except SourceUnavailable as exc:
            return build_snapshot(
                date=date, language=language, period=period, source=source,
                status="unavailable", requested=count, repos=[], error=str(exc),
            )
        except ParseError as exc:
            return build_snapshot(
                date=date, language=language, period=period, source=source,
                status="unavailable", requested=count, repos=[],
                error=f"trending page layout not recognised: {exc}",
            )
        chosen = select_trending(rows, language, excludes, count)
        status = "ok" if chosen["repos"] else "empty"
        repos = chosen["repos"]
        enrich(repos, runner)
        return build_snapshot(
            date=date, language=language, period=period, source=source,
            status=status, requested=count, repos=repos, error=None,
            extra={
                "candidates_seen": chosen["candidates_seen"],
                "excluded": chosen["excluded"],
                "wrong_language": chosen["wrong_language"],
            },
        )

    # search source: never labelled as trending
    try:
        candidates = search_candidates(
            language or "python", count, dt.date.fromisoformat(date), runner
        )
    except RuntimeError as exc:
        return build_snapshot(
            date=date, language=language, period=period, source=source,
            status="unavailable", requested=count, repos=[], error=str(exc),
        )
    kept = [r for r in candidates if r["full_name"] not in excludes][:count]
    enrich(kept, runner)
    status = "ok" if kept else "empty"
    return build_snapshot(
        date=date, language=language, period=period, source=source,
        status=status, requested=count, repos=kept, error=None,
        extra={"search_window_days": SEARCH_WINDOW_DAYS},
    )


def write_outputs(
    snapshot: Dict[str, Any], out_dir: Path, language: str, period: str,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    source = "trending" if snapshot["source"] == "github-trending" else "search"
    name = f"{snapshot['discovery_date']}-{language or 'all'}-{period}-{source}.json"
    (out_dir / name).write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    repos = "".join(f"{r['full_name']}\n" for r in snapshot["repos"])
    (out_dir / "today.repos").write_text(repos, encoding="utf-8")


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Discover GitHub trending repositories.")
    parser.add_argument("--source", choices=SOURCES, default="trending")
    parser.add_argument("--language", default="python",
                        help="language slug, or empty for all languages")
    parser.add_argument("--period", choices=PERIODS, default="daily")
    parser.add_argument("--count", type=int, default=5)
    parser.add_argument("--date", default=None,
                        help="YYYY-MM-DD, defaults to today in UTC")
    parser.add_argument("--out", default="reports/discovery")
    parser.add_argument("--config", default="config/discovery.json")
    parser.add_argument("--exclude", default="scripts/lint_exclude.txt")
    args = parser.parse_args(argv)

    if args.count < 1:
        parser.error("--count must be at least 1")
    date = args.date or dt.datetime.now(dt.timezone.utc).date().isoformat()
    config = load_config(Path(args.config))
    excludes = read_excludes(Path(args.exclude))
    out_dir = Path(args.out)

    snapshot = run_discovery(
        source=args.source, language=args.language, period=args.period,
        count=args.count, date=date, config=config, excludes=excludes,
    )
    write_outputs(snapshot, out_dir, args.language, args.period)

    hist_path = out_dir / "history" / f"{args.language or 'all'}-{args.period}.json"
    if snapshot["source"] == "github-trending":
        history = json.loads(hist_path.read_text(encoding="utf-8")) if hist_path.exists() else {"days": []}
        history = update_history(history, snapshot)
        hist_path.parent.mkdir(parents=True, exist_ok=True)
        hist_path.write_text(json.dumps(history, indent=2) + "\n", encoding="utf-8")

    print(f"discovery {date} {snapshot['source']} {args.language or 'all'} "
          f"{args.period}: status={snapshot['status']} repos={len(snapshot['repos'])}")
    if snapshot["status"] in ("unavailable",):
        print(f"::warning::{snapshot['error']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
