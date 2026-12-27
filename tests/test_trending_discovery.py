"""Tests for scripts/trending_discovery.py: URLs, parsing, fetch failures,
filtering, ranking, history, search labelling and the disabled gate."""

import datetime as dt
import json
import urllib.error
from pathlib import Path

import pytest

from scripts import trending_discovery as td

FIXTURE = Path(__file__).parent / "fixtures" / "github_trending_python_daily.html"
CONFIG_ON = {"trending_html": {"enabled": True}, "max_retries": 2}
CONFIG_OFF = {"trending_html": {"enabled": False}}


@pytest.fixture
def html_text():
    return FIXTURE.read_text(encoding="utf-8")


# ----------------------------------------------------------------- URLs

def test_trending_url_for_language_and_period():
    assert td.trending_url("python", "daily") == "https://github.com/trending/python?since=daily"
    assert td.trending_url("python", "weekly") == "https://github.com/trending/python?since=weekly"
    assert td.trending_url("", "monthly") == "https://github.com/trending?since=monthly"


def test_trending_url_rejects_unknown_period():
    with pytest.raises(ValueError):
        td.trending_url("python", "hourly")


# -------------------------------------------------------------- parsing

def test_parse_fixture_rows_in_page_order(html_text):
    rows = td.parse_trending_html(html_text)
    assert [r["rank"] for r in rows] == [1, 2, 3]
    assert [r["full_name"] for r in rows] == [
        "example-org/alpha-agent",
        "example-org/beta-lint",
        "example-org/gamma-web",
    ]


def test_parse_reads_stars_forks_language_description(html_text):
    first = td.parse_trending_html(html_text)[0]
    assert first["stars"] == 12345
    assert first["forks"] == 1002
    assert first["language"] == "Python"
    assert first["description"] == "An example agent & toolkit"
    assert first["url"] == "https://github.com/example-org/alpha-agent"


def test_parse_reads_daily_star_growth(html_text):
    first = td.parse_trending_html(html_text)[0]
    assert first["stars_gained"] == 576
    assert first["stars_gained_window"] == "daily"


def test_parse_maps_weekly_window(html_text):
    second = td.parse_trending_html(html_text)[1]
    assert second["stars_gained"] == 1204
    assert second["stars_gained_window"] == "weekly"


def test_parse_missing_gain_is_none_not_zero():
    text = (FIXTURE.read_text(encoding="utf-8"))
    # strip the gain text from the first row only
    text = text.replace("576 stars today", "", 1)
    first = td.parse_trending_html(text)[0]
    assert first["stars_gained"] is None
    assert first["stars_gained_window"] is None


def test_parse_recognised_empty_page_returns_no_rows():
    text = '<html data-hydro-click="TRENDING_REPOSITORIES_PAGE"></html>'
    assert td.parse_trending_html(text) == []


def test_parse_unrecognised_page_raises():
    with pytest.raises(td.ParseError):
        td.parse_trending_html("<html><body>maintenance page</body></html>")


def test_parse_row_without_name_raises():
    text = '<article class="Box-row"><p>no heading</p></article>'
    with pytest.raises(td.ParseError):
        td.parse_trending_html(text)


def test_parse_row_without_star_count_raises():
    text = (
        '<article class="Box-row"><h2><a href="/o/r">o / r</a></h2>'
        '<span itemprop="programmingLanguage">Python</span></article>'
    )
    with pytest.raises(td.ParseError):
        td.parse_trending_html(text)


# ------------------------------------------------------------ fetching

class _Resp:
    def __init__(self, body):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _http_error(code, retry_after=None):
    headers = {"Retry-After": retry_after} if retry_after else {}
    return urllib.error.HTTPError("https://x", code, "err", headers, None)


def test_fetch_retries_429_then_succeeds():
    calls = []
    sleeps = []

    def opener(req, timeout):
        calls.append(timeout)
        if len(calls) == 1:
            raise _http_error(429, retry_after="3")
        return _Resp(b"ok")

    out = td.fetch_html("https://x", "ua", timeout=5, max_retries=2,
                        opener=opener, sleep=sleeps.append)
    assert out == "ok"
    assert len(calls) == 2
    assert sleeps == [3.0]
    assert calls == [5, 5]


def test_fetch_gives_up_after_bounded_5xx_retries():
    sleeps = []

    def opener(req, timeout):
        raise _http_error(503)

    with pytest.raises(td.SourceUnavailable, match="3 attempts"):
        td.fetch_html("https://x", "ua", max_retries=2, opener=opener, sleep=sleeps.append)
    assert len(sleeps) == 2


def test_fetch_network_timeout_is_unavailable():
    def opener(req, timeout):
        raise TimeoutError("timed out")

    with pytest.raises(td.SourceUnavailable):
        td.fetch_html("https://x", "ua", max_retries=1, opener=opener, sleep=lambda s: None)


def test_fetch_404_fails_immediately_without_retry():
    calls = []

    def opener(req, timeout):
        calls.append(1)
        raise _http_error(404)

    with pytest.raises(td.SourceUnavailable, match="404"):
        td.fetch_html("https://x", "ua", max_retries=3, opener=opener, sleep=lambda s: None)
    assert len(calls) == 1


def test_fetch_sends_identifying_user_agent():
    seen = {}

    def opener(req, timeout):
        seen["ua"] = req.get_header("User-agent")
        return _Resp(b"ok")

    td.fetch_html("https://x", "TrendSentry/1.0 test", opener=opener, sleep=lambda s: None)
    assert seen["ua"] == "TrendSentry/1.0 test"


# ----------------------------------------------- disabled gate and failures

def test_trending_disabled_makes_no_network_call():
    def fetch(url):
        raise AssertionError("must not fetch when disabled")

    snap = td.run_discovery(
        source="trending", language="python", period="daily", count=5,
        date="2026-12-14", config=CONFIG_OFF, excludes=set(), fetch=fetch,
    )
    assert snap["status"] == "disabled"
    assert snap["repos"] == []
    assert snap["source"] == "github-trending"


def test_trending_unavailable_does_not_fall_back_to_search():
    def fetch(url):
        raise td.SourceUnavailable("down")

    def runner(argv):
        raise AssertionError("search must not run when trending is unavailable")

    snap = td.run_discovery(
        source="trending", language="python", period="daily", count=5,
        date="2026-12-14", config=CONFIG_ON, excludes=set(), fetch=fetch, runner=runner,
    )
    assert snap["status"] == "unavailable"
    assert snap["repos"] == []
    assert "down" in snap["error"]


def test_trending_layout_change_is_unavailable_not_empty():
    snap = td.run_discovery(
        source="trending", language="python", period="daily", count=5,
        date="2026-12-14", config=CONFIG_ON, excludes=set(),
        fetch=lambda url: "<html>new design</html>", runner=None,
    )
    assert snap["status"] == "unavailable"
    assert "layout" in snap["error"]


# ------------------------------------------------ filtering and ranking

def _row(rank, name, language="Python", stars=100):
    return {"rank": rank, "full_name": name, "url": f"https://github.com/{name}",
            "description": "", "language": language, "stars": stars, "forks": 1,
            "stars_gained": None, "stars_gained_window": None}


def test_select_applies_exclusions_and_keeps_true_ranks():
    rows = [_row(1, "a/one"), _row(2, "bad/skip"), _row(3, "a/three"), _row(4, "a/four")]
    chosen = td.select_trending(rows, "python", {"bad/skip"}, count=2)
    assert chosen["excluded"] == ["bad/skip"]
    assert [r["full_name"] for r in chosen["repos"]] == ["a/one", "a/three"]
    assert [r["rank"] for r in chosen["repos"]] == [1, 3]


def test_select_drops_wrong_language_rows():
    rows = [_row(1, "a/js", language="JavaScript"), _row(2, "a/py", language="Python")]
    chosen = td.select_trending(rows, "python", set(), count=5)
    assert chosen["wrong_language"] == ["a/js"]
    assert [r["full_name"] for r in chosen["repos"]] == ["a/py"]


def test_select_count_limits_output():
    rows = [_row(i, f"a/r{i}") for i in range(1, 8)]
    assert len(td.select_trending(rows, "python", set(), count=5)["repos"]) == 5


def test_read_excludes_ignores_comments_and_blanks(tmp_path):
    p = tmp_path / "ex.txt"
    p.write_text("# comment\n\nOwner/Repo  \n", encoding="utf-8")
    assert td.read_excludes(p) == {"Owner/Repo"}


def test_read_excludes_missing_file_is_empty(tmp_path):
    assert td.read_excludes(tmp_path / "none.txt") == set()


# ------------------------------------------------------------- history

def _snap(date, names_ranks):
    repos = [{"full_name": n, "rank": r, "stars": 1, "stars_gained": 5,
              "stars_gained_window": "daily", "url": "u", "language": "Python",
              "description": "", "forks": 1, "created_at": None, "updated_at": None,
              "metadata_error": None} for n, r in names_ranks]
    return {"source": "github-trending", "status": "ok", "discovery_date": date,
            "language": "python", "trending_period": "daily", "repos": repos}


def test_history_first_day_marks_everything_new():
    h = td.update_history({"days": []}, _snap("2026-12-13", [("a/x", 1), ("a/y", 2)]))
    diff = h["days"][0]["diff"]
    assert diff["compared_with"] is None
    assert diff["new"] == ["a/x", "a/y"]


def test_history_diff_new_remaining_disappeared_and_rank_change():
    h = td.update_history({"days": []}, _snap("2026-12-13", [("a/x", 1), ("a/y", 2)]))
    h = td.update_history(h, _snap("2026-12-14", [("a/y", 1), ("a/z", 2)]))
    diff = h["days"][-1]["diff"]
    assert diff["compared_with"] == "2026-12-13"
    assert diff["new"] == ["a/z"]
    assert diff["disappeared"] == ["a/x"]
    assert diff["remaining"] == ["a/y"]
    assert diff["rank_changes"] == {"a/y": 1}  # moved from 2 to 1


def test_history_same_day_twice_is_idempotent():
    h = td.update_history({"days": []}, _snap("2026-12-13", [("a/x", 1)]))
    h = td.update_history(h, _snap("2026-12-13", [("a/x", 1)]))
    assert len(h["days"]) == 1


def test_history_ignores_search_and_failed_snapshots():
    search = _snap("2026-12-14", [("a/x", 1)])
    search["source"] = "github-search"
    failed = _snap("2026-12-14", [("a/x", 1)])
    failed["status"] = "unavailable"
    assert td.update_history({"days": []}, search) == {"days": []}
    assert td.update_history({"days": []}, failed) == {"days": []}


def test_history_skips_empty_ok_snapshot():
    empty = _snap("2026-12-14", [])
    assert td.update_history({"days": []}, empty) == {"days": []}


# -------------------------------------------------------------- search

def test_search_candidates_are_labelled_not_trending():
    payload = {"items": [
        {"full_name": "a/one", "html_url": "https://github.com/a/one", "description": None,
         "language": "Python", "stargazers_count": 900, "forks_count": 5, "archived": False,
         "created_at": "2026-12-01T00:00:00Z", "updated_at": "2026-12-10T00:00:00Z"},
        {"full_name": "a/old", "html_url": "https://github.com/a/old", "description": "x",
         "language": "Python", "stargazers_count": 800, "forks_count": 1, "archived": True,
         "created_at": "2026-12-01T00:00:00Z", "updated_at": "2026-12-10T00:00:00Z"},
    ]}

    def runner(argv):
        if argv[2].startswith("search/repositories"):
            return payload
        return {"created_at": "x", "updated_at": "y", "description": None, "language": None}

    snap = td.run_discovery(
        source="search", language="python", period="daily", count=5,
        date="2026-12-14", config=CONFIG_OFF, excludes=set(), runner=runner,
    )
    assert snap["source"] == "github-search"
    assert snap["source_label"] == "GitHub Search (not trending)"
    assert [r["full_name"] for r in snap["repos"]] == ["a/one"]
    assert snap["repos"][0]["trending_period"] is None
    assert snap["repos"][0]["discovery_source"] == "github-search"


def test_search_failure_is_unavailable():
    def runner(argv):
        raise RuntimeError("gh api failed")

    snap = td.run_discovery(
        source="search", language="python", period="daily", count=5,
        date="2026-12-14", config=CONFIG_OFF, excludes=set(), runner=runner,
    )
    assert snap["status"] == "unavailable"


def test_enrich_failure_keeps_repo_and_records_error():
    recs = [{"rank": 1, "full_name": "a/one", "url": "u", "description": "",
             "language": "Python", "stars": 1, "forks": 1}]

    def runner(argv):
        raise RuntimeError("rate limited")

    td.enrich(recs, runner)
    assert recs[0]["metadata_error"] == "rate limited"
    assert recs[0]["created_at"] is None


def test_snapshot_record_has_required_metadata(html_text):
    rows = td.parse_trending_html(html_text)
    snap = td.build_snapshot(
        date="2026-12-14", language="python", period="daily", source="trending",
        status="ok", error=None, requested=5, repos=rows[:1],
    )
    rec = snap["repos"][0]
    for key in ("full_name", "url", "description", "language", "stars", "forks",
                "created_at", "updated_at", "trending_period", "discovery_date",
                "discovery_source", "stars_gained"):
        assert key in rec
    assert rec["discovery_source"] == "github-trending"
    assert rec["trending_period"] == "daily"
    assert rec["discovery_date"] == "2026-12-14"
    assert snap["timezone"] == "UTC"


def test_outputs_write_snapshot_and_repos_file(tmp_path):
    snap = td.build_snapshot(
        date="2026-12-14", language="python", period="daily", source="trending",
        status="ok", error=None, requested=5,
        repos=[{"rank": 1, "full_name": "a/one", "url": "u", "description": "",
                "language": "Python", "stars": 1, "forks": 1}],
    )
    td.write_outputs(snap, tmp_path, "python", "daily")
    data = json.loads((tmp_path / "2026-12-14-python-daily-trending.json").read_text(encoding="utf-8"))
    assert data["repos"][0]["full_name"] == "a/one"
    assert (tmp_path / "today.repos").read_text(encoding="utf-8") == "a/one\n"


def test_today_is_utc_date_when_not_given(tmp_path, monkeypatch):
    cfg = tmp_path / "c.json"
    cfg.write_text(json.dumps(CONFIG_OFF), encoding="utf-8")
    rc = td.main(["--source", "trending", "--out", str(tmp_path / "out"),
                  "--config", str(cfg), "--exclude", str(tmp_path / "none.txt")])
    assert rc == 0
    expected = dt.datetime.now(dt.timezone.utc).date().isoformat()
    assert (tmp_path / "out" / f"{expected}-python-daily-trending.json").exists()


def test_cli_rejects_zero_count(tmp_path):
    with pytest.raises(SystemExit):
        td.main(["--count", "0", "--out", str(tmp_path)])
