# TrendSentry

**Discover. Scan. Secure. Every Day.**

TrendSentry finds the most-starred Python repositories created in the last 30 days, scans them for code quality and security issues, and publishes the results as committed reports and a GitHub Pages dashboard. Scheduled GitHub Actions run the whole pipeline each day. The repository is `ravimahey/engineering-automation`.

**Live dashboard:** https://ravimahey.github.io/engineering-automation/

[![Trending Python Lint Scan](https://github.com/ravimahey/engineering-automation/actions/workflows/trending-lint.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/trending-lint.yml)
[![Trending Python Security Scan](https://github.com/ravimahey/engineering-automation/actions/workflows/security-scan.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/security-scan.yml)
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
- [Daily scanning pipeline](#daily-scanning-pipeline)
- [Code quality analysis (Ruff)](#code-quality-analysis-ruff)
- [Security analysis (Bandit and Semgrep)](#security-analysis-bandit-and-semgrep)
- [Daily reports](#daily-reports)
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

- **Daily trending discovery.** Each run selects the most-starred recent Python repositories from a GitHub search. This is a star-count proxy, not GitHub's trending page.
- **Code quality analysis.** [Ruff](https://docs.astral.sh/ruff/) checks each repository with its default rules.
- **Security scanning.** [Bandit](https://bandit.readthedocs.io/) and [Semgrep](https://semgrep.dev/) (OWASP rule pack) flag potential security issues.
- **Daily reports.** Each run commits Markdown, HTML and JSON reports, plus the raw scanner output.
- **Historical record.** Reports are kept by date in the repository and listed on the dashboard. Days are not compared or trended.
- **GitHub Pages dashboard.** The latest lint and security summaries, with links to every day's reports.

A third workflow, **Daily Engineering Maintenance**, checks this repository itself: validation, a secret-pattern scan, a dependency check and the test suite.

---

## How it works

The lint scan and the security scan are separate scheduled workflows. Each one runs discovery and selection on its own, then does its own scan. The diagram shows the shared steps.

```mermaid
flowchart TD
    S["GitHub Actions scheduler<br/>lint 05:00 UTC, security 06:00 UTC"] --> D["Daily trending discovery<br/>gh search: Python, created in last 30 days, over 100 stars"]
    D --> X["Exclusions<br/>scripts/lint_exclude.txt"]
    X --> R["Repository selection<br/>top N by stars, default N = 5"]
    R --> C["Shallow clone, read only<br/>nothing installed or run"]
    C --> L["Ruff 0.17.7 lint scan"]
    C --> B["Bandit 1.9.4 and Semgrep 1.189.0<br/>p/owasp-top-ten"]
    L --> LF["Lint findings"]
    B --> SF["Security findings"]
    LF --> RG["Report generator<br/>lint_trending_report.py and lint_security_report.py"]
    SF --> RG
    RG --> F["Markdown, HTML and JSON reports"]
    F --> G["Workflow commits reports and docs/ to main"]
    G --> P["build_site.py writes docs/<br/>GitHub Pages dashboard"]
```

---

## Daily scanning pipeline

### Discovery and selection

GitHub does not provide an official public API for its trending page, and TrendSentry does not use one. `scripts/select_trending_python.sh` runs this search through the `gh` CLI:

| Filter | Value |
| :--- | :--- |
| Language | `python` |
| Created | after the date 30 days ago |
| Stars | more than 100 |
| Archived | excluded |
| Sort | stars, descending |

The script requests three times the number of repositories needed, removes excluded repositories, and keeps the first N. It applies no other ranking.

**What this is:** a list of popular Python repositories created recently.
**What it is not:** GitHub's trending list, which uses a ranking GitHub does not publish.

### Exclusions

`scripts/lint_exclude.txt` lists repositories to skip, one `owner/name` per line. Lines starting with `#` are comments. Both scans use the same selection script, so the list applies to both. It currently excludes `Hut-hzf/ung220z-tool`, whose description is a device credential-extraction tool.

### Volume

Five repositories per run by default. The workflows pass the `repo_count` input, which defaults to 5. The 30-day window is not passed by the workflows, so scheduled runs always use 30 days.

### Languages

Python only. Repositories in other languages are not scanned, because building or installing them would run their code. Discovery filters on the `python` language label, which GitHub assigns from the repository's code.

### Duplicates

TrendSentry does not record which repositories were scanned on earlier days. A repository can be selected and scanned again on later days. Each day's reports are separate files.

---

## Code quality analysis (Ruff)

`scripts/lint_repo.sh` clones each repository with `git clone --depth 1` and runs:

```bash
ruff check --isolated --output-format json .
```

- **Version:** Ruff 0.17.7, pinned in `trending-lint.yml`.
- **Configuration:** `--isolated` ignores the scanned repository's own Ruff settings. Every repository is checked with the same default rules.
- **Findings:** each has a file, line, column, rule code and message. The reports group findings by repository and rule.
- **Output:** the raw JSON is saved per repository, and the reports are built from it.

Ruff reports style and correctness issues, such as unused imports (`F401`). It does not report vulnerabilities.

---

## Security analysis (Bandit and Semgrep)

`scripts/security_repo.sh` shallow-clones each repository and runs two tools:

| Tool | Version | Command | Scope |
| :--- | :--- | :--- | :--- |
| Bandit | 1.9.4 | `bandit -r . -f json -q` | Bandit's full test set |
| Semgrep | 1.189.0 | `semgrep scan --config p/owasp-top-ten --json --metrics=off --quiet` | The `p/owasp-top-ten` rule pack only |

- **OWASP.** Semgrep runs only the OWASP Top 10 rule pack. The OWASP column is filled only when a rule carries OWASP metadata. Many rows leave it empty, and this has not been checked rule by rule.
- **CWE.** Bandit reports a CWE ID for most of its tests. Semgrep reports one when the rule provides it.
- **Severity.** Bandit's HIGH, MEDIUM and LOW are kept. Semgrep's ERROR, WARNING and INFO map to HIGH, MEDIUM and LOW.

In the current reports, Bandit's most frequent rules are `B101` (`assert` used, 6,109 results), `B603` and `B404` (subprocess use), `B607`, `B310` and `B105` (hardcoded password strings). Many of these appear in test code.

### What the findings mean

Static analysis reads code without running it. **Each finding is a potential issue that needs human review.** It is not a confirmed vulnerability. Many findings are false positives or are in test code. The reports show severity counts so the High findings can be reviewed first.

---

## Daily reports

Each run writes these files to the repository.

**Lint** (`reports/linting/`):

| File | Contents |
| :--- | :--- |
| `YYYY-MM-DD-trending-python.md` | Summary table, then up to 200 issues per repository |
| `YYYY-MM-DD-trending-python.html` | Self-contained page, up to 500 issues per repository |
| `YYYY-MM-DD-trending-python.json` | Summary and every issue |
| `raw/YYYY-MM-DD/<owner>_<repo>.ruff.json` | Raw Ruff output |
| `raw/YYYY-MM-DD/<owner>_<repo>.name` | The repository's `owner/name` |

**Security** (`reports/security/`):

| File | Contents |
| :--- | :--- |
| `YYYY-MM-DD-security-scan.md` | Totals by severity, top rules, and up to 300 findings per repository |
| `YYYY-MM-DD-security-scan.html` | The same data, up to 500 findings per repository |
| `YYYY-MM-DD-security-scan.json` | Every normalized finding from both tools, with severity, rule, file, line, CWE and OWASP label |
| `security-raw/YYYY-MM-DD/<owner>_<repo>.bandit.json` | Raw Bandit output |
| `security-raw/YYYY-MM-DD/<owner>_<repo>.semgrep.json` | Raw Semgrep output |

Representative paths from the repository: `reports/linting/2026-12-14-trending-python.md` and `reports/security/2026-12-14-security-scan.html`.

**Maintenance:** `reports/daily-maintenance.md` holds the validation, secret-scan, dependency and test results for this repository, with an audit history of past runs.

The **severity breakdown** is in each security report's summary, and **repository-level findings** are in each repository's section. The JSON files are the complete record. Markdown and HTML truncate long lists.

Raw scanner output is committed to the repository but not shown on the dashboard. See [What the reports can expose](#what-the-reports-can-expose).

---

## Live dashboard

**https://ravimahey.github.io/engineering-automation/**

`scripts/build_site.py` builds `docs/index.html` and copies the reports into `docs/reports/`. It does this in both trending workflows, right before they commit. The dashboard shows:

- the latest lint summary: issues and top rules per repository
- the latest security summary: totals by severity and top rules per repository
- a list of every day's reports, as HTML, Markdown and JSON
- a link to the maintenance report

Raw scanner output is not copied to the dashboard. GitHub Pages serves `docs/` from `main`.

The dashboard lists days. It does not chart trends, compare days, or score repository health.

---

## GitHub Actions automation

| Workflow | File | Schedule (UTC) | Schedule (UTC+5) | Manual inputs | Commits |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Trending Python Lint Scan | [`trending-lint.yml`](.github/workflows/trending-lint.yml) | 05:00 daily | 10:00 daily | `repo_count` (default 5) | `reports/linting/`, `docs/` |
| Trending Python Security Scan | [`security-scan.yml`](.github/workflows/security-scan.yml) | 06:00 daily | 11:00 daily | `repo_count` (default 5) | `reports/security/`, `docs/` |
| Daily Engineering Maintenance | [`daily-maintenance.yml`](.github/workflows/daily-maintenance.yml) | 04:00 daily | 09:00 daily | `dry_run` | `reports/daily-maintenance.md` |

Every workflow can also be started from the Actions tab (`workflow_dispatch`).

**Scheduled runs:** the maintenance workflow has scheduled runs on record (2026-12-11, 12 and 13). The lint and security schedules had not fired when this README was written, so only manual runs are confirmed for those two.

### Permissions and secrets
- Each workflow requests `contents: write` and nothing else.
- The only secret used is the automatic `GITHUB_TOKEN`. No other secrets are configured.
- Third-party actions are pinned to full commit SHAs: `actions/checkout` at `v4.2.2` and `actions/setup-python` at `v5.4.0`.

### Commit and push
- The lint and security workflows commit their reports and `docs/`, run `git pull --rebase origin main`, then push to `main`.
- Their commit messages end with `[skip ci]`, so the push does not start another run.
- The maintenance workflow commits `reports/daily-maintenance.md` only when the file changed.

### Concurrency and timeouts
- Lint and security share the concurrency group `trending-reports-main`, so they never push at the same time.
- Maintenance uses `daily-maintenance-<ref>`.
- Timeouts: maintenance 15 minutes, lint 20 minutes, security 30 minutes.

### Known workflow warning
The runs log a GitHub warning that `actions/checkout` and `actions/setup-python` target Node.js 20, which is deprecated and is forced to run on Node.js 24. The pins need updating. See [Known limitations](#known-limitations-and-roadmap).

---

## Repository structure

```
engineering-automation/
├── .github/workflows/
│   ├── daily-maintenance.yml       repo checks, 04:00 UTC
│   ├── trending-lint.yml           Ruff scan of trending repos, 05:00 UTC
│   └── security-scan.yml           Bandit and Semgrep scan of trending repos, 06:00 UTC
├── scripts/
│   ├── select_trending_python.sh   discovery and selection (gh search)
│   ├── lint_exclude.txt            repositories skipped by both scans
│   ├── lint_repo.sh                clone and Ruff scan of one repository
│   ├── scan_trending_python.sh     lint pipeline for the selected repositories
│   ├── lint_trending_report.py     builds lint Markdown, HTML and JSON
│   ├── security_repo.sh            clone and Bandit and Semgrep scan of one repository
│   ├── scan_security_trending.sh   security pipeline for the selected repositories
│   ├── lint_security_report.py     builds security Markdown, HTML and JSON
│   ├── build_site.py               builds the dashboard in docs/
│   ├── validate.py                 repository and workflow checks
│   ├── security_check.py           secret-pattern scan, .gitignore policy, PyPI check
│   └── generate_report.py          builds reports/daily-maintenance.md
├── tests/
│   ├── test_validate.py
│   ├── test_security_check.py
│   └── test_generate_report.py
├── reports/
│   ├── daily-maintenance.md
│   ├── linting/                    lint reports and raw/ output
│   └── security/                   security reports and security-raw/ output
├── docs/                           GitHub Pages dashboard (generated)
├── requirements.txt                PyYAML and pytest for the maintenance workflow
├── .gitattributes                  keeps shell, YAML and Python files LF
└── .gitignore
```

---

## Local setup

### Prerequisites
- Git and Python 3.12
- [GitHub CLI](https://cli.github.com/) (`gh`), logged in
- A bash shell. The scan scripts are bash. On Windows, use Git Bash or WSL.
- Semgrep does not run on Windows in this project, so run the security scan on Linux, macOS or WSL.

### Clone and install

```bash
git clone https://github.com/ravimahey/engineering-automation.git
cd engineering-automation
python -m pip install -r requirements.txt
python -m pip install ruff==0.17.7 bandit==1.9.4 semgrep==1.189.0
```

### Log in to the GitHub CLI

```bash
gh auth login
```

Discovery calls the GitHub search API through `gh`, so it needs a logged-in session. Without one, the selection step fails.

### Run the maintenance checks

```bash
python scripts/validate.py --json-out reports/validation_results.json
python scripts/security_check.py --json-out reports/security_results.json
pytest tests/ -v
```

`test_no_secrets_in_repository` currently fails. See [Known limitations](#known-limitations-and-roadmap).

### Run the lint scan

```bash
bash scripts/scan_trending_python.sh 5 reports/linting
```

The first argument is the number of repositories. The second is the output folder.

### Run the security scan

```bash
bash scripts/scan_security_trending.sh 5 reports/security
```

Same arguments as the lint scan. Needs Semgrep, so use Linux, macOS or WSL.

### Rebuild the dashboard

```bash
python scripts/build_site.py
```

This reads `reports/` and writes `docs/`. The workflows run it as `python3`.

---

## Configuration

These are the settings that exist in the repository.

| Setting | Where | Default | How to change it |
| :--- | :--- | :--- | :--- |
| Repository count | `repo_count` input in the lint and security workflows; first argument of the scan scripts | 5 | Pass a value when starting the workflow |
| Excluded repositories | `scripts/lint_exclude.txt` | `Hut-hzf/ung220z-tool` | One `owner/name` per line; `#` starts a comment |
| Discovery window | second argument of `select_trending_python.sh` | 30 days | The workflows do not pass it; change the script default |
| Star threshold | `stars:>100` in `select_trending_python.sh` | 100 | Edit the script |
| Ruff version | `trending-lint.yml` | 0.17.7 | Edit the pin |
| Bandit and Semgrep versions | `security-scan.yml` | 1.9.4 and 1.189.0 | Edit the pins |
| Semgrep rule pack | `security_repo.sh` | `p/owasp-top-ten` | Edit the script |
| Schedules | `cron` in each workflow | 04:00, 05:00, 06:00 UTC | Edit the workflow |
| Maintenance dry run | `dry_run` input of `daily-maintenance.yml` | off | Set `true` to run the checks without committing or pushing the report |
| Secrets | none | `GITHUB_TOKEN` only | No other secrets are used |

---

## Security and safety

- **Public repositories only.** Discovery uses GitHub's public repository search.
- **Read-only, shallow clones.** Each repository is cloned with `--depth 1` into a temporary folder and only read.
- **Nothing is executed.** Scanned repositories are not installed, built or run.
- **Scanner settings are fixed by TrendSentry.** Ruff runs with `--isolated`, so the repository's Ruff settings are ignored. Semgrep runs one named rule pack with `--metrics=off` and does not load config from the scanned repository. Bandit runs without a config file. Semgrep still honors a `.semgrepignore` file in the scanned repository, which can hide findings.
- **Nothing is posted back.** The scans do not comment on, open issues in, or otherwise write to scanned repositories.
- **Restricted permissions.** Each workflow requests `contents: write` only.

### What the reports can expose

Scanner output can contain text from the scanned code:

- **Scanner messages.** Bandit's hardcoded-password message quotes the matched string, for example `Possible hardcoded password: 'app-password-for-test'`. The Markdown, HTML and JSON reports copy these messages.
- **Source snippets in raw output.** Bandit's raw JSON has a `code` field with the matched source lines. Semgrep's raw JSON has a `lines` field with the matched code.
- **Where it is visible.** The raw files are committed to a public repository, so anyone can read them on GitHub. The dashboard does not copy them.

**Current mitigation:** the dashboard does not copy raw output, and Ruff's output contains no source snippets.

**Remaining risk:** TrendSentry does not redact scanner messages or snippets. If a scanned repository contains a real hardcoded credential, that value would be committed in the Bandit and Semgrep files, the Markdown and HTML reports, and the JSON. Removing it later would also need a git history rewrite. The current findings are test placeholders only.

**Visible effect now:** running the secret-pattern scan on this repository today reports 36 findings, all in the generated security reports. The last scheduled maintenance runs passed because they ran before those reports were committed. The next scheduled maintenance run will read them.

---

## Known limitations and roadmap

### Currently implemented
- Daily discovery of the top N Python repositories by star count, from repositories created in the last 30 days, with an exclusion list
- Ruff lint scans with a pinned version and isolated settings
- Bandit and Semgrep (OWASP rule pack) security scans with pinned versions
- Markdown, HTML, JSON and raw output for each scan, committed to the repository
- A GitHub Pages dashboard with the latest summaries and links to every day's reports
- A daily maintenance check of this repository: validation, secret-pattern scan, `.gitignore` policy, PyPI version check, and tests

### Known issues
1. **Secret-pattern check reports the scan output.** The generated security reports match the secret patterns, so the check reports 36 findings. The test `test_no_secrets_in_repository` fails for this reason.
2. **Scanner output is committed unredacted.** See [What the reports can expose](#what-the-reports-can-expose).
3. **Lint and security schedules not yet observed.** Only manual runs of those two are confirmed.
4. **Node.js 20 deprecation.** The pinned `actions/checkout` and `actions/setup-python` are flagged by GitHub and run on Node.js 24.
5. **No repository history.** Repositories are not tracked across days, so the same repository can be scanned again.
6. **Discovery is a proxy.** Star count among recent repositories is not GitHub's trending list. The scheduled window is fixed at 30 days.
7. **Python only.** Other languages are not scanned.
8. **Truncated Markdown and HTML.** Long lists are cut off. The JSON has every finding.
9. **OWASP labels are sparse.** Many Semgrep results carry no OWASP label.
10. **Maintenance JSON not kept.** Only `reports/daily-maintenance.md` is committed.
11. **Semgrep is not run on Windows here.** Use Linux, macOS or WSL.
12. **No license.** See [License](#license).

### Planned improvements
These are ideas only. None of them is implemented.
- More programming languages
- Better trending discovery
- Daily star-growth tracking
- Repository health scoring
- Historical comparison between days
- Additional security scanners
- Better vulnerability prioritization
- An interactive dashboard
- Redaction of scanner messages and snippets before commit

---

## Contributing

1. Fork the repository and clone your fork.
2. Create a branch.
3. Make your change. Keep shell, YAML and Python files LF, as `.gitattributes` requires.
4. Run the checks:
   ```bash
   python scripts/validate.py --json-out reports/validation_results.json
   pytest tests/ -v
   ```
   `test_no_secrets_in_repository` currently fails, so say so in your pull request.
5. Open a pull request against `main`.

Workflow changes must keep explicit `permissions`, full-SHA action pins and `timeout-minutes`. `validate.py` checks these. It also warns when a `concurrency` group is missing.

---

## License

This repository has no LICENSE file. The code is not licensed for reuse until a license is added.
