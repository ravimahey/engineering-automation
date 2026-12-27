# TrendSentry

**Discover. Scan. Secure. Every Day.**

TrendSentry discovers repositories on GitHub, scans them with Ruff, Bandit and Semgrep (OWASP rule pack), and publishes the results as committed reports and a GitHub Pages dashboard. The repository is `ravimahey/engineering-automation`.

**Live dashboard:** https://ravimahey.github.io/engineering-automation/

> **Status: trending discovery is built but switched off.** Reading `github.com/trending` is disabled in `config/discovery.json` until the scraping question below is decided. While it is off, the daily run records "disabled" and scans nothing. See [Trending source and GitHub's terms](#trending-source-and-githubs-terms).

[![Trending Discovery and Scans](https://github.com/ravimahey/engineering-automation/actions/workflows/trending.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/trending.yml)
[![Daily Engineering Maintenance](https://github.com/ravimahey/engineering-automation/actions/workflows/daily-maintenance.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/daily-maintenance.yml)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-automation-2088FF?logo=githubactions&logoColor=white)
![Ruff 0.17.7](https://img.shields.io/badge/Ruff-0.17.7-D7FF64?logo=ruff&logoColor=black)
![Bandit 1.9.4](https://img.shields.io/badge/Bandit-1.9.4-yellow)
![Semgrep 1.189.0](https://img.shields.io/badge/Semgrep-1.189.0-12B981)

> **No license.** This repository has no LICENSE file. The code is not licensed for reuse.

---

## Contents

- [What is TrendSentry?](#what-is-trendsentry)
- [How it works](#how-it-works)
- [Discovery](#discovery)
- [Trending source and GitHub's terms](#trending-source-and-githubs-terms)
- [Code quality analysis (Ruff)](#code-quality-analysis-ruff)
- [Security analysis (Bandit and Semgrep)](#security-analysis-bandit-and-semgrep)
- [Reports](#reports)
- [Trending history](#trending-history)
- [Live dashboard](#live-dashboard)
- [GitHub Actions automation](#github-actions-automation)
- [Repository structure](#repository-structure)
- [Local setup](#local-setup)
- [Configuration](#configuration)
- [Security and safety](#security-and-safety)
- [Known limitations and roadmap](#known-limitations-and-roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## What is TrendSentry?

- **Discovery.** One discovery step per run produces a list of repositories for a language and period. Each repository's source is recorded: `github-trending` or `github-search`.
- **Trending history.** Each successful trending day is kept, with the repositories that are new, still listed, or gone since the previous day, and their rank changes.
- **Scanning.** The Ruff, Bandit and Semgrep scanners read the same discovered list. Nothing from a scanned repository is installed or run.
- **Reports.** Markdown, HTML and JSON reports, plus raw scanner output, committed to the repository.
- **Dashboard.** GitHub Pages shows the discovered list, labelled by source, with lint and security counts for the same day.

The separate **Daily Engineering Maintenance** workflow checks this repository itself: validation, a secret-pattern scan, a dependency check and tests.

---

## How it works

```mermaid
flowchart TD
    S["GitHub Actions schedule<br/>06:00 UTC daily"] --> D["Discover job<br/>trending_discovery.py"]
    D --> T{"Source"}
    T -->|"trending: enabled in config"| TR["github.com/trending/python?since=daily<br/>rows, ranks, stars, stars gained"]
    T -->|"search: labelled NOT trending"| SR["GitHub Search API<br/>recent, most-starred"]
    TR --> X["Exclusions and language filter"]
    SR --> X
    X --> M["Metadata from the REST API<br/>created and updated dates"]
    M --> A["Artifact: snapshot, history, today.repos"]
    A --> L["Lint job: Ruff 0.17.7"]
    A --> B["Security job: Bandit 1.9.4 and Semgrep 1.189.0"]
    L --> P["Publish job: one commit<br/>reports, history, docs/"]
    B --> P
    P --> G["GitHub Pages dashboard"]
```

The lint and security jobs run only when discovery found repositories and the language is Python.

---

## Discovery

`scripts/trending_discovery.py` is the single discovery module. Run it as:

```bash
python scripts/trending_discovery.py --source trending --language python --period daily --count 5
```

| Option | Values | Default |
| :--- | :--- | :--- |
| `--source` | `trending`, `search` | `trending` |
| `--language` | any GitHub language slug, or empty for all languages | `python` |
| `--period` | `daily`, `weekly`, `monthly` (trending only) | `daily` |
| `--count` | 1 to 25 in the workflow | 5 |
| `--date` | `YYYY-MM-DD` | today, UTC |

### Discovery categories

| Category | Status |
| :--- | :--- |
| Daily GitHub Trending | Implemented. Off until the trending source is enabled. |
| Weekly GitHub Trending | Implemented, same switch as daily. Use `--period weekly`. |
| Monthly GitHub Trending | Implemented, same switch as daily. Use `--period monthly`. |
| Recently created, most-starred repositories | Implemented as the `search` source. Labelled as not trending. |
| Fastest-growing repositories | **Not implemented.** No reliable source is wired in. |

### How trending rows are read
With the trending source enabled, the script reads `https://github.com/trending/<language>?since=<period>`. GitHub has no official API for this page, so the script parses the HTML rows. From each row it takes:

- full name, URL and description
- language
- total stars and forks
- the rank, which is the row's position on the page
- stars gained in the window (`stars today`, `stars this week`, `stars this month`)

Repositories are then filtered:
1. Repositories in `scripts/lint_exclude.txt` are removed.
2. Rows whose language does not match the requested language are removed.
3. The first `--count` remaining rows are kept, in their original rank order.

Created and updated dates come from the GitHub REST API (`repos/{owner}/{name}`). If that lookup fails, the repository is kept with `metadata_error` set and the date fields null.

### Failure handling
- **Timeouts and retries.** Requests time out after 20 seconds and retry up to 3 times on 429, 5xx and network errors. `Retry-After` is honoured up to 60 seconds. Other HTTP errors, such as 404, fail at once.
- **Unavailable source.** The snapshot status becomes `unavailable` with the error. The script does not switch to search results.
- **Layout change.** If the page no longer matches the expected structure, the status is `unavailable` with "layout not recognised". It is not reported as an empty list.
- **Disabled.** With the switch off, the status is `disabled`. No network request is made.
- **Empty.** A recognised page with no matching rows gives status `empty`.
- **Rate limits.** API calls retry once after a 60-second wait when the error looks like a rate limit.

### Discovery output

Each run writes to `reports/discovery/`:

| File | Contents |
| :--- | :--- |
| `<date>-<language>-<period>-trending.json` or `...-search.json` | Snapshot: status, error, and one record per repository |
| `today.repos` | `owner/name` per line, in rank order. The scanners read this file. |
| `history/<language>-<period>.json` | Day-by-day trending history. Trending snapshots only. |

Each repository record holds: `rank`, `full_name`, `url`, `description`, `language`, `stars`, `forks`, `created_at`, `updated_at`, `trending_period`, `discovery_date` (UTC), `discovery_source`, `source_label`, `stars_gained`, `stars_gained_window`, `metadata_error`.

`stars_gained` is `null` for search results, because search has no daily growth figure.

### Dates and time zone
Everything is computed in UTC. The schedule runs at 06:00 UTC so the UTC day has finished. This assumes GitHub's "today" list changes at UTC midnight. GitHub does not document the exact cut-off, so this is an assumption.

---

## Trending source and GitHub's terms

Reading `github.com/trending` is the only way to get GitHub's actual trending list, and it is the reason this upgrade exists. Before it is switched on, the terms should be decided:

- **robots.txt.** `https://github.com/robots.txt` does not disallow `/trending` for all user agents.
- **Acceptable use policy.** GitHub's [acceptable use policy](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) describes scraping as extracting information "via an automated process, such as a bot or webcrawler". It lists two permitted uses of information from the service, whether scraped or not: research with open-access publication, and archiving.
- **Assessment.** A scheduled dashboard does not clearly fall under either permitted use. The policy does not explicitly forbid it either, and the decision is yours.

**Options:**
1. **Keep trending off.** The pipeline stays in place, and only the `search` source runs, when someone starts it manually.
2. **Enable trending.** Set `trending_html.enabled` to `true` in `config/discovery.json`. Requests are one per run, with a descriptive User-Agent.
3. **Use a different source.** GitHub Archive publishes hourly public event data, including star events, which could compute daily star counts without scraping. It has not been measured or built. The data volume would need checking before it is used.

---

## Code quality analysis (Ruff)

`scripts/lint_repo.sh` shallow-clones each repository (`git clone --depth 1`) and runs:

```bash
ruff check --isolated --output-format json .
```

- **Version:** Ruff 0.17.7, pinned in `trending.yml`.
- **Configuration:** `--isolated` ignores the scanned repository's Ruff settings, so every repository is checked with the same default rules.
- **Findings:** each has a file, line, column, rule code and message.

Ruff reports style and correctness issues such as unused imports (`F401`). It does not report vulnerabilities.

---

## Security analysis (Bandit and Semgrep)

`scripts/security_repo.sh` shallow-clones each repository and runs:

| Tool | Version | Command | Scope |
| :--- | :--- | :--- | :--- |
| Bandit | 1.9.4 | `bandit -r . -f json -q` | Bandit's full test set |
| Semgrep | 1.189.0 | `semgrep scan --config p/owasp-top-ten --json --metrics=off --quiet` | The OWASP Top 10 rule pack only |

- **OWASP.** Semgrep runs only the `p/owasp-top-ten` pack. The OWASP column is filled only when a rule carries OWASP metadata. Many rows leave it empty, and this has not been checked rule by rule.
- **CWE.** Bandit gives a CWE ID for most tests. Semgrep gives one when the rule provides it.
- **Severity.** Bandit's HIGH, MEDIUM and LOW are kept. Semgrep's ERROR, WARNING and INFO map to HIGH, MEDIUM and LOW.

In the current reports, the most frequent Bandit rules are `B101` (`assert` used, about 6,100 results), `B603` and `B404` (subprocess), `B607`, `B310` and `B105` (hardcoded password strings). Many are in test code.

**These are potential issues for human review, not confirmed vulnerabilities.** Static analysis reads code without running it, and many findings are false positives or are in test code.

---

## Reports

Each run writes:

**Lint** (`reports/linting/`):

| File | Contents |
| :--- | :--- |
| `<date>-trending-python.md` | Summary table, then up to 200 issues per repository |
| `<date>-trending-python.html` | Page with up to 500 issues per repository |
| `<date>-trending-python.json` | Summary and every issue |
| `raw/<date>/<owner>_<repo>.ruff.json` | Raw Ruff output |

**Security** (`reports/security/`):

| File | Contents |
| :--- | :--- |
| `<date>-security-scan.md` | Totals by severity, top rules, and up to 300 findings per repository |
| `<date>-security-scan.html` | Same data, up to 500 findings per repository |
| `<date>-security-scan.json` | Every normalized finding, with severity, rule, file, line, CWE and OWASP label |
| `security-raw/<date>/<owner>_<repo>.bandit.json` and `.semgrep.json` | Raw scanner output |

Example: `reports/security/2026-12-14-security-scan.html`.

Scan reports dated **2026-12-14 and earlier** were selected by GitHub Search, not GitHub Trending. The dashboard says so.

**Discovery:** see [Discovery output](#discovery-output).

**Maintenance:** `reports/daily-maintenance.md`.

### Sensitive content in reports
Scanner output can include text from the scanned code. The Bandit and Semgrep files contain matched source lines (see [Security and safety](#security-and-safety)).

---

## Trending history

`history/<language>-<period>.json` keeps one entry per successful trending day:

- the repositories listed that day, with rank, stars and stars gained
- a diff against the previous recorded day: `new`, `remaining`, `disappeared`, and `rank_changes` (positive means the repository moved up)

Rules:
- Only trending snapshots with at least one repository are recorded. Search, failed, disabled and empty snapshots are not.
- Running the same date twice replaces that day's entry.
- The history is kept separate from scan findings.

---

## Live dashboard

https://ravimahey.github.io/engineering-automation/

`scripts/build_site.py` writes `docs/index.html` and copies the reports and discovery files into `docs/reports/`. The dashboard shows:

- **Today's GitHub Trending repositories.** Each snapshot is labelled **Actual GitHub Trending** or **GitHub Search: NOT trending**. Non-ok statuses are shown with their reason. A table shows rank, repository, language, stars, forks, stars gained, lint issues and security findings for the same day. Repositories new since the previous day are marked NEW.
- **Trending history.** The last 14 days: listed, new, remaining and disappeared counts.
- **Lint and security** latest summaries, with links to every day's reports.
- **Daily maintenance** link.

Raw scanner output is not copied to the dashboard. GitHub Pages serves `docs/` from `main`.

---

## GitHub Actions automation

| Workflow | File | Schedule | Manual inputs | Commits |
| :--- | :--- | :--- | :--- | :--- |
| Trending Discovery and Scans | [`trending.yml`](.github/workflows/trending.yml) | 06:00 UTC daily | `source`, `language`, `period`, `repo_count` | `reports/discovery/`, `reports/linting/`, `reports/security/`, `docs/` |
| Daily Engineering Maintenance | [`daily-maintenance.yml`](.github/workflows/daily-maintenance.yml) | 04:00 UTC daily | `dry_run` | `reports/daily-maintenance.md` |

Schedule in UTC+5: trending 11:00, maintenance 09:00.

### Jobs in `trending.yml`

1. **discover.** Runs discovery once and uploads the snapshot, history and repository list as an artifact.
2. **lint** and **security.** Download the same artifact and scan the same repositories. They run only if discovery found repositories and the language is Python.
3. **publish.** Runs after discovery and the scans. It builds the dashboard and makes one commit with `[skip ci]`, then rebases and pushes.

Lint and security no longer commit on their own, so there are no racing commits. The workflow has one concurrency group, `trending-reports-main`, and `cancel-in-progress: false`.

### Permissions and secrets
- Workflow-level permissions are empty. Each job sets only what it needs. Only `publish` has `contents: write`.
- The only secret is the automatic `GITHUB_TOKEN`.
- Actions are pinned to full commit SHAs. The artifact actions are `upload-artifact` v7.0.2 and `download-artifact` v8.0.2.

### Timeouts and artifacts
- discover 15 min, lint 20 min, security 30 min, publish 10 min.
- Artifacts are kept for 14 days.

### Manual runs
Use the Actions tab, or:

```bash
gh workflow run trending.yml -f source=search -f language=python -f period=daily -f repo_count=5
```

`source=search` gives a discovery run that is labelled NOT trending.

> **Not yet run in Actions.** `trending.yml` has been checked for YAML and passes `validate.py`. It has not run in GitHub Actions. A workflow file must be on the default branch before manual runs work.

### Node.js warning
Runs show a GitHub warning that `actions/checkout` and `actions/setup-python` target Node.js 20. They run on Node.js 24. The pins need updating.

---

## Repository structure

```
engineering-automation/
├── .github/workflows/
│   ├── trending.yml                 discover, lint, security, publish (06:00 UTC)
│   └── daily-maintenance.yml        repo checks (04:00 UTC)
├── config/
│   └── discovery.json               trending switch, User-Agent, timeouts, retries
├── scripts/
│   ├── trending_discovery.py        discovery: trending and search sources, history
│   ├── scan_trending_python.sh      Ruff scan of the discovered repositories
│   ├── lint_repo.sh                 clone and Ruff scan of one repository
│   ├── lint_trending_report.py      lint Markdown, HTML and JSON
│   ├── scan_security_trending.sh    Bandit and Semgrep scan of the discovered repositories
│   ├── security_repo.sh             clone and Bandit and Semgrep scan of one repository
│   ├── lint_security_report.py      security Markdown, HTML and JSON
│   ├── build_site.py                dashboard in docs/
│   ├── lint_exclude.txt             repositories skipped by discovery
│   ├── validate.py                  repository and workflow checks
│   ├── security_check.py            secret-pattern scan, .gitignore policy, PyPI check
│   └── generate_report.py           reports/daily-maintenance.md
├── tests/
│   ├── fixtures/github_trending_python_daily.html   synthetic trending page for parser tests
│   ├── test_trending_discovery.py
│   ├── test_validate.py
│   ├── test_security_check.py
│   └── test_generate_report.py
├── reports/
│   ├── discovery/                   snapshots, today.repos, history/
│   ├── linting/                     lint reports and raw/
│   ├── security/                    security reports and security-raw/
│   └── daily-maintenance.md
├── docs/                            GitHub Pages dashboard (generated)
├── requirements.txt
├── .gitattributes                   keeps shell, YAML and Python files LF
└── .gitignore
```

---

## Local setup

### Prerequisites
- Git, Python 3.12, bash
- [GitHub CLI](https://cli.github.com/) (`gh`), logged in
- Ruff 0.17.7, Bandit 1.9.4 and Semgrep 1.189.0 for the scans. Semgrep is not run on Windows here, so use Linux, macOS or WSL.

```bash
git clone https://github.com/ravimahey/engineering-automation.git
cd engineering-automation
python -m pip install -r requirements.txt
python -m pip install ruff==0.17.7 bandit==1.9.4 semgrep==1.189.0
gh auth login
```

### Run discovery

```bash
python scripts/trending_discovery.py --source search --count 5 --date 2026-12-14
python scripts/trending_discovery.py --source trending --count 5   # only if enabled in config
```

### Run the scans on a discovery result

```bash
bash scripts/scan_trending_python.sh 5 reports/linting reports/discovery/today.repos
bash scripts/scan_security_trending.sh 5 reports/security reports/discovery/today.repos
```

### Run the maintenance checks and tests

```bash
python scripts/validate.py --json-out reports/validation_results.json
python scripts/security_check.py --json-out reports/security_results.json
pytest tests/ -v
```

`test_no_secrets_in_repository` currently fails. See [Known limitations](#known-limitations-and-roadmap).

### Rebuild the dashboard

```bash
python scripts/build_site.py
```

---

## Configuration

| Setting | Where | Default | Notes |
| :--- | :--- | :--- | :--- |
| Trending source on or off | `trending_html.enabled` in `config/discovery.json` | `false` | Off until decided. See [Trending source and GitHub's terms](#trending-source-and-githubs-terms). |
| User-Agent | `user_agent` in `config/discovery.json` | `TrendSentry/1.0 (+repo URL)` | Sent with every trending request |
| Timeout and retries | `timeout_seconds`, `max_retries` in `config/discovery.json` | 20 s, 3 | Applies to trending requests |
| Source | `source` workflow input | `trending` | `search` is labelled NOT trending |
| Language | `language` workflow input | `python` | Scanners run only for Python |
| Period | `period` workflow input | `daily` | `weekly` and `monthly` apply to trending only |
| Repository count | `repo_count` workflow input (1 to 25) | 5 | |
| Exclusions | `scripts/lint_exclude.txt` | `Hut-hzf/ung220z-tool` | One `owner/name` per line; `#` starts a comment |
| Search window | `SEARCH_WINDOW_DAYS` in `trending_discovery.py` | 30 days | Search source only |
| Star threshold for search | `stars:>100` in `trending_discovery.py` | 100 | Search source only |
| Ruff, Bandit, Semgrep versions | `trending.yml` | 0.17.7, 1.9.4, 1.189.0 | Pinned |
| Semgrep rule pack | `security_repo.sh` | `p/owasp-top-ten` | |
| Schedules | `cron` in each workflow | 04:00 and 06:00 UTC | |
| Secrets | none | `GITHUB_TOKEN` only | |

---

## Security and safety

- **Public repositories only.** Discovery reads public data.
- **Read-only, shallow clones.** Each repository is cloned with `--depth 1` and only read.
- **Nothing is executed.** Scanned repositories are not installed, built or run.
- **Scanner settings are fixed by TrendSentry.** Ruff runs with `--isolated`. Semgrep runs one named rule pack with metrics off and does not load the scanned repository's config. Bandit runs without a config file. Semgrep honours a `.semgrepignore` in the scanned repository, which can hide findings.
- **No writes to scanned repositories.** Nothing is posted, commented on or opened there.
- **Restricted permissions.** Read-only by default. Only the publish job can write.
- **Trending source is off.** It makes no requests until enabled.

### What the reports can expose
- **Scanner messages.** Bandit's hardcoded-password message quotes the matched text, for example `Possible hardcoded password: 'app-password-for-test'`. The reports copy these messages.
- **Source lines in raw output.** Bandit's raw JSON has a `code` field, and Semgrep's raw JSON has a `lines` field. Both hold source code from the scanned repository.
- **Visibility.** The repository is public, so committed raw files are readable on GitHub. The dashboard does not copy them.

**Current mitigation:** the dashboard does not show raw output, and Ruff's output has no source lines.

**Remaining risk:** nothing is redacted. If a scanned repository has a real hardcoded credential, that value would be committed. Removing it later would need a history rewrite. The current findings are test placeholders only.

**Visible effect now:** the secret-pattern check reports 36 findings, all in the generated security reports. The next scheduled maintenance run reads them.

---

## Known limitations and roadmap

### Implemented
- Discovery module with trending (daily, weekly, monthly; off by default) and search sources
- Language and exclusion filtering, true ranks, timeouts, retries, and status reporting for every failure mode
- Metadata from the REST API: created and updated dates
- Trending history with new, remaining, disappeared and rank-change tracking
- Ruff, Bandit and Semgrep scans reading one shared discovery result
- One publish job with one commit and one concurrency group
- Dashboard sections for trending, history, lint and security, with source labels
- Unit tests for URLs, parsing, fetch failures, filtering, ranking, history, search labelling and the disabled gate (36 tests)

### Known issues
1. **Trending is off.** Until it is enabled, the daily run scans nothing. This is a decision, not a bug.
2. **Trending workflow not run in Actions yet.** It has been checked locally only. The dashboard was built locally from a synthetic fixture.
3. **Secret-pattern check reports scan output.** 36 findings, all in the security reports. `test_no_secrets_in_repository` fails for this reason.
4. **Scanner output is committed unredacted.** See [What the reports can expose](#what-the-reports-can-expose).
5. **Fastest-growing discovery is not implemented.**
6. **Daily growth is trending-only.** Search results have no star-growth figure.
7. **Day boundary is assumed.** GitHub's daily cut-off is not documented.
8. **Python only for scanning.** Other languages can be discovered, but the scanners skip them.
9. **Truncated Markdown and HTML.** The JSON holds everything.
10. **OWASP labels are sparse.**
11. **Node.js 20 warning** for the pinned checkout and setup-python actions.
12. **No license.**
13. **Duplicate clones.** Lint and security each clone the repositories.

### Planned improvements (not implemented)
- Fastest-growing repositories
- Repository health scoring
- Redaction of scanner messages and source lines before commit
- A measured alternative daily-growth source, such as GitHub Archive
- More languages, once scanners support them
- An interactive dashboard

---

## Contributing

1. Fork the repository and create a branch.
2. Make the change. Keep shell, YAML and Python files LF.
3. Run `python -m pytest tests -v` and `python scripts/validate.py`. The secret-pattern test currently fails.
4. Open a pull request against `main`.

Workflows need explicit permissions, full-SHA action pins and `timeout-minutes`. `validate.py` checks these.

---

## License

No license file is included. Do not reuse the code until a license is added.
