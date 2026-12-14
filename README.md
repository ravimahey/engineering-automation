# TrendSentry

**Discover. Scan. Secure. Every Day.**

TrendSentry finds the most-starred Python repositories created in the last 30 days, scans them with Ruff, Bandit and Semgrep, and publishes the results as committed reports and a GitHub Pages dashboard. Each scan is a scheduled GitHub Actions run. The repository is named `engineering-automation`.

**Live dashboard:** https://ravimahey.github.io/engineering-automation/

[![Trending Python Lint Scan](https://github.com/ravimahey/engineering-automation/actions/workflows/trending-lint.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/trending-lint.yml)
[![Trending Python Security Scan](https://github.com/ravimahey/engineering-automation/actions/workflows/security-scan.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/security-scan.yml)
[![Daily Engineering Maintenance](https://github.com/ravimahey/engineering-automation/actions/workflows/daily-maintenance.yml/badge.svg)](https://github.com/ravimahey/engineering-automation/actions/workflows/daily-maintenance.yml)
![Python 3.12](https://img.shields.io/badge/Python-3.12-blue)
![Ruff 0.17.7](https://img.shields.io/badge/Ruff-0.17.7-orange)
![Bandit 1.9.4](https://img.shields.io/badge/Bandit-1.9.4-yellow)
![Semgrep 1.189.0](https://img.shields.io/badge/Semgrep-1.189.0-purple)

> No license file is included. The repository is not licensed for reuse until one is added.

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

---

## What is TrendSentry?

- **Daily trending discovery.** Each run selects the top repositories from a GitHub search. This is a star-count proxy, not GitHub's trending page (see [Daily scanning pipeline](#daily-scanning-pipeline)).
- **Code quality analysis.** Ruff checks each repository with a fixed rule set.
- **Security scanning.** Bandit and Semgrep (OWASP rule pack) flag potential security issues in each repository.
- **Daily reports.** Each run commits Markdown, HTML and JSON reports, plus the raw scanner output.
- **Historical record.** Reports are kept by date in the repository and listed on the dashboard. The dashboard does not compare days.
- **GitHub Pages dashboard.** The latest lint and security summaries, with links to every day's reports.

A separate daily maintenance check runs against this repository itself: validation, a secret-pattern scan, a dependency check, and the test suite.

---

## How it works

The lint scan and the security scan are two separate scheduled workflows. Each one does its own discovery and selection. The diagram shows both pipelines.

```mermaid
flowchart TD
    S["GitHub Actions schedule<br/>lint 05:00 UTC, security 06:00 UTC"] --> D["Discovery: gh search repositories<br/>Python, created in last 30 days, over 100 stars"]
    D --> X["Exclusions: scripts/lint_exclude.txt"]
    X --> R["Selection: top N by stars<br/>default N = 5"]
    R --> C["Shallow clone of each repo<br/>read only, nothing installed or run"]
    C --> L["Ruff 0.17.7 --isolated<br/>lint workflow"]
    C --> B["Bandit 1.9.4 and Semgrep 1.189.0<br/>p/owasp-top-ten, security workflow"]
    L --> LR["Raw ruff JSON and repo name"]
    B --> BR["Raw Bandit and Semgrep JSON"]
    LR --> RG["Report builders<br/>lint_trending_report.py, lint_security_report.py"]
    BR --> RG
    RG --> F["Markdown, HTML and JSON reports"]
    F --> G["Workflow commits reports and docs/"]
    G --> P["build_site.py builds docs/<br/>GitHub Pages serves /docs"]
```

---

## Daily scanning pipeline

### Discovery and selection
GitHub has no official public API for trending repositories, and TrendSentry does not use one. `scripts/select_trending_python.sh` runs this GitHub repository search through the `gh` CLI:

- language `python`
- created after the date 30 days ago
- more than 100 stars
- archived repositories removed
- sorted by stars, descending

The script keeps the first N results after exclusions. It does not compute any ranking beyond star order.

Star count is a proxy for popularity. The output is "popular Python repositories created recently", not GitHub's trending list.

### Exclusions
`scripts/lint_exclude.txt` lists repositories to skip, one `owner/name` per line. Both scan workflows use the same selection script, so the list applies to both. Currently it excludes `Hut-hzf/ung220z-tool`, whose description is a device credential-extraction tool.

### Volume
Five repositories per run by default. Each workflow reads the `repo_count` input, and the scheduled runs use the default.

### Supported languages
Python only. Repositories in other languages are not scanned, because building or installing them would run their code. Discovery filters on `language:python`, so the repos themselves are Python projects by GitHub's language label.

### Duplicates
TrendSentry does not track which repositories were scanned on earlier days. A repository that stays popular can be selected and scanned again on later days, and each day's report is a separate file.

---

## Code quality analysis (Ruff)

`scripts/lint_repo.sh` runs:

```bash
ruff check --isolated --output-format json .
```

- **Version:** Ruff 0.17.7, pinned in `trending-lint.yml`.
- **Configuration:** `--isolated` ignores the scanned repository's own Ruff configuration, so every repository is checked with the same default rules.
- **Findings:** each finding has a file, line, column, rule code and message. The reports group findings by repository and rule.
- **Output:** the raw JSON per repository is saved, and the reports are built from it.

Ruff findings are style and correctness issues, such as import ordering (`I001`) and unused imports (`F401`). They are not vulnerability reports.

---

## Security analysis (Bandit and Semgrep)

`scripts/security_repo.sh` runs two tools on each repository:

| Tool | Version | Command | What it reports |
| :--- | :--- | :--- | :--- |
| Bandit | 1.9.4 | `bandit -r . -f json -q` | Python security issues, using Bandit's full test set |
| Semgrep | 1.189.0 | `semgrep scan --config p/owasp-top-ten --json --metrics=off` | Findings from the `p/owasp-top-ten` rule pack |

- **OWASP rules.** Semgrep runs only the `p/owasp-top-ten` pack. The OWASP column in the reports is filled only when a rule carries OWASP metadata, so most rows leave it empty.
- **CWE mapping.** Bandit reports a CWE ID for most of its tests. Semgrep reports a CWE when the rule provides one.
- **Severity.** Bandit's HIGH, MEDIUM and LOW are kept as they are. Semgrep's ERROR, WARNING and INFO map to HIGH, MEDIUM and LOW.

### Static analysis limits
Static analysis reads code without running it. Its findings are **potential issues that need human review**, not confirmed vulnerabilities. Many findings are false positives or are in test code. For example, most Bandit findings in one repository are `B101` (`assert` in test code). The security dashboard shows counts so the high-severity findings can be reviewed first.

---

## Daily reports

Each run writes these files to the repository.

**Lint** (`reports/linting/`):

| File | Contents |
| :--- | :--- |
| `2026-12-14-trending-python.md` | Summary table and up to 200 issues per repository |
| `2026-12-14-trending-python.html` | Self-contained page with up to 500 issues per repository |
| `2026-12-14-trending-python.json` | Summary and every issue |
| `raw/2026-12-14/<owner>_<repo>.ruff.json` | Raw Ruff output |
| `raw/2026-12-14/<owner>_<repo>.name` | The repository's `owner/name` |

**Security** (`reports/security/`):

| File | Contents |
| :--- | :--- |
| `2026-12-14-security-scan.md` | Summary with total, High, Medium, Low and top rules, and up to 300 findings per repository |
| `2026-12-14-security-scan.html` | Same data, up to 500 findings per repository |
| `2026-12-14-security-scan.json` | Normalized findings from both tools, with severity, rule, file, line, CWE and OWASP labels |
| `security-raw/2026-12-14/<owner>_<repo>.bandit.json` | Raw Bandit output |
| `security-raw/2026-12-14/<owner>_<repo>.semgrep.json` | Raw Semgrep output |

**Maintenance:** `reports/daily-maintenance.md`, with the validation, secret-scan, dependency and test results for this repository.

A **severity breakdown** is in each security report summary. Repository-level findings are in each report's per-repository section. The JSON files are the complete record. The Markdown and HTML files truncate long lists.

Raw scanner output is committed to the repository, and it is not shown on the dashboard. See [Security and safety](#security-and-safety).

---

## Live dashboard

https://ravimahey.github.io/engineering-automation/

The dashboard is `docs/index.html`, generated by `scripts/build_site.py`. It shows:

- the latest lint summary (issues, files, top rules per repository)
- the latest security summary (total, High, Medium, Low, top rules per repository)
- for each scan, a list of every day's reports as HTML, Markdown and JSON
- a link to the latest maintenance report

`build_site.py` copies the reports into `docs/reports/`. It does not copy raw scanner output. Both trending workflows rebuild the site before they commit. GitHub Pages serves `/docs` on `main`.

The dashboard lists days. It does not chart trends, compare days, or score repository health.

---

## GitHub Actions automation

| Workflow | File | Schedule | Manual run | Commits |
| :--- | :--- | :--- | :--- | :--- |
| Trending Python Lint Scan | [`trending-lint.yml`](.github/workflows/trending-lint.yml) | 05:00 UTC daily | Yes, with `repo_count` | `reports/linting/`, `docs/` |
| Trending Python Security Scan | [`security-scan.yml`](.github/workflows/security-scan.yml) | 06:00 UTC daily | Yes, with `repo_count` | `reports/security/`, `docs/` |
| Daily Engineering Maintenance | [`daily-maintenance.yml`](.github/workflows/daily-maintenance.yml) | 04:00 UTC daily | Yes | `reports/daily-maintenance.md` |

The UTC schedules in readable form: the lint scan at 05:00 UTC, the security scan at 06:00 UTC, and maintenance at 04:00 UTC.

### Manual runs
Start any workflow from the Actions tab (`workflow_dispatch`). The two trending workflows take a `repo_count` input, which defaults to 5.

### Permissions
Each workflow requests `contents: write` only. The only secret the workflows use is the automatic `GITHUB_TOKEN`. No other secrets are configured or used.

### Commit and push
Each trending workflow commits its reports and `docs/`, then runs `git pull --rebase origin main` and pushes to `main`. Commit messages carry `[skip ci]`, so the push does not start another run. The maintenance workflow commits its report only when the file changed.

### Concurrency
The lint and security workflows share the concurrency group `trending-reports-main`, so they never push at the same time. The maintenance workflow uses its own group, `daily-maintenance-<ref>`.

### Timeouts
Maintenance: 15 minutes. Lint: 20 minutes. Security: 30 minutes.

---

## Repository structure

```
engineering-automation/
├── .github/workflows/
│   ├── daily-maintenance.yml     repo health checks, 04:00 UTC
│   ├── trending-lint.yml         Ruff scan of trending repos, 05:00 UTC
│   └── security-scan.yml         Bandit and Semgrep scan of trending repos, 06:00 UTC
├── scripts/
│   ├── select_trending_python.sh discovery and selection (gh search)
│   ├── lint_exclude.txt          repositories excluded from both scans
│   ├── lint_repo.sh              clone and Ruff scan of one repository
│   ├── scan_trending_python.sh   lint pipeline for the selected repositories
│   ├── lint_trending_report.py   builds lint Markdown, HTML and JSON
│   ├── security_repo.sh          clone and Bandit and Semgrep scan of one repository
│   ├── scan_security_trending.sh security pipeline for the selected repositories
│   ├── lint_security_report.py   builds security Markdown, HTML and JSON
│   ├── build_site.py             builds the GitHub Pages dashboard in docs/
│   ├── validate.py               repository and workflow checks
│   ├── security_check.py         secret-pattern scan, .gitignore policy, PyPI check
│   └── generate_report.py        builds reports/daily-maintenance.md
├── tests/
│   ├── test_validate.py
│   ├── test_security_check.py
│   └── test_generate_report.py
├── reports/
│   ├── daily-maintenance.md
│   ├── linting/                  lint reports and raw/ output
│   └── security/                 security reports and security-raw/ output
├── docs/                         GitHub Pages dashboard (generated)
├── requirements.txt              PyYAML and pytest for the maintenance workflow
├── .gitattributes                keeps shell, YAML and Python files LF
└── .gitignore
```

---

## Local setup

### Prerequisites
- Git
- Python 3.12
- [GitHub CLI](https://cli.github.com/) (`gh`), authenticated
- Ruff 0.17.7 and Bandit 1.9.4, for the local scans
- Semgrep 1.189.0, for the security scan. Semgrep does not run on Windows, so use Linux, macOS or WSL.
- A bash shell. The scripts are bash. On Windows, use Git Bash or WSL.

### Clone and install

```bash
git clone https://github.com/ravimahey/engineering-automation.git
cd engineering-automation
python -m pip install -r requirements.txt
python -m pip install ruff==0.17.7 bandit==1.9.4 semgrep==1.189.0
```

### Authenticate the GitHub CLI

```bash
gh auth login
```

The discovery step calls the GitHub search API through `gh`, so it needs an authenticated session.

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

Arguments: the number of repositories, then the output folder.

### Run the security scan

```bash
bash scripts/scan_security_trending.sh 5 reports/security
```

Arguments: the number of repositories, then the output folder. Requires Semgrep, so run it on Linux, macOS or WSL.

### Rebuild the dashboard

```bash
python scripts/build_site.py
```

This reads the reports in `reports/` and writes `docs/`. The workflows run it as `python3`, which is what Linux runners provide.

---

## Configuration

Only these options exist in the repository.

| Option | Where | Default | Notes |
| :--- | :--- | :--- | :--- |
| Repository count | `repo_count` input of the lint and security workflows, and the script's first argument | 5 | Scheduled runs use the default |
| Excluded repositories | `scripts/lint_exclude.txt` | `Hut-hzf/ung220z-tool` | One `owner/name` per line, `#` for comments |
| Discovery window | Second argument of `select_trending_python.sh` | 30 days | Not passed by the workflows. Change the script's default to change the scheduled window. |
| Star threshold | `stars:>100` in `select_trending_python.sh` | 100 | Edit the script to change |
| Ruff version | `trending-lint.yml` | 0.17.7 | Pinned |
| Bandit and Semgrep versions | `security-scan.yml` | 1.9.4 and 1.189.0 | Pinned |
| Semgrep rule pack | `security_repo.sh` | `p/owasp-top-ten` | Edit the script to change |
| Schedules | `cron` in each workflow | 04:00, 05:00, 06:00 UTC | Edit the workflow to change |
| Secrets | none | only `GITHUB_TOKEN` | No other secrets are configured |

---

## Security and safety

- **Public repositories only.** Discovery uses GitHub's public repository search.
- **Read-only clones.** Each repository is cloned shallow into a temporary folder and only read.
- **Nothing executed.** Scanned repositories are not installed, built or run. Ruff, Bandit and Semgrep only read source files.
- **Scanner configuration is fixed by TrendSentry.** Ruff runs with `--isolated`, which ignores the repository's Ruff config. Semgrep runs only the named rule pack with `--metrics=off`, and never loads config from the scanned repository. Bandit runs without a config file. Semgrep still honors a `.semgrepignore` file in the scanned repository, which can hide findings.
- **No comments or issues are posted** to scanned repositories.
- **Restricted workflow permissions.** Each workflow requests `contents: write` only.

### What the reports can expose
Scanner output can include text from the scanned code. The committed files contain:

- **Scanner messages.** Bandit's hardcoded-password message quotes the matched string, for example `Possible hardcoded password: '...'`. The Markdown, HTML and JSON reports copy these messages.
- **Source snippets in raw output.** Bandit's raw JSON has a `code` field with the matched source line. Semgrep's raw JSON has a `lines` field with the matched code.
- **Where they are committed.** The raw files are in `reports/security/security-raw/`. The Pages dashboard does not copy them, but the repository is public, so the raw files are visible on GitHub.

**Current mitigation:** the dashboard does not copy raw output, and the Ruff raw output has no source snippets. TrendSentry does not redact scanner messages or raw source snippets.

**Remaining risk:** if a scanned repository contains a real hardcoded credential, its value would appear in the committed Bandit and Semgrep files and in the reports. The current findings are test placeholders, such as `app-password-for-test`. The daily secret-pattern scan flags those generated files, and its test fails for that reason (see below).

---

## Known limitations and roadmap

### Currently implemented
- Daily discovery of the top N Python repositories by star count, from repositories created in the last 30 days, with an exclusion list
- Ruff lint scans with a pinned version and isolated configuration
- Bandit and Semgrep (OWASP pack) security scans with pinned versions
- Markdown, HTML, JSON and raw output for each scan, committed to the repository
- A GitHub Pages dashboard with the latest summaries and links to every day's reports
- A daily maintenance check on this repository: validation, secret-pattern scan, `.gitignore` policy, PyPI version check, and tests

### Known issues
1. **The secret-pattern test fails.** `tests/test_security_check.py::test_no_secrets_in_repository` fails because the generated security reports contain quoted placeholder strings and source snippets. The maintenance report shows this as a warning.
2. **Scanner output is committed unredacted.** See [What the reports can expose](#what-the-reports-can-expose).
3. **No repository history.** Repositories are not tracked across days, so the same repository can be scanned again and again.
4. **Discovery is a proxy.** Star count among recent repositories is not GitHub's trending list.
5. **Python only.** Other languages are not scanned.
6. **Truncated Markdown and HTML.** Long lists are cut off. The JSON has every finding.
7. **OWASP labels are sparse.** Most Semgrep rules in the pack do not carry OWASP metadata, so the column is often empty.
8. **Maintenance JSON not kept.** Only `reports/daily-maintenance.md` is committed.
9. **Node 20 warning.** The pinned `actions/checkout` and `actions/setup-python` versions run on Node 20, which GitHub has deprecated.
10. **Scheduled runs not yet confirmed.** The workflows were run manually. The first scheduled runs had not been observed when this README was written.
11. **Semgrep does not run on Windows.** Run the security scan on Linux, macOS or WSL.

### Planned improvements
These are ideas only. None is implemented.
- More programming languages
- Better trending discovery
- Daily star-growth tracking
- Repository health scoring
- Historical comparison between days
- Additional security scanners
- Better vulnerability prioritization
- An interactive dashboard
- Redaction of scanner messages and raw snippets before commit

---

## Contributing

1. Fork the repository and clone your fork.
2. Create a branch for your change.
3. Make your change. Keep shell, YAML and Python files LF, as `.gitattributes` requires.
4. Run the checks:
   ```bash
   python scripts/validate.py --json-out reports/validation_results.json
   pytest tests/ -v
   ```
   `test_no_secrets_in_repository` currently fails, so note that in your pull request.
5. Open a pull request against `main` with a description of the change.

Workflow changes must keep explicit `permissions`, pinned action SHAs, a `timeout-minutes` value and a `concurrency` group. `validate.py` checks these.

---

## License

No license file is included in this repository. Do not reuse the code until a license is added.
