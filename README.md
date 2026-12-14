# engineering-automation

Scheduled GitHub Actions that check this repository's health, scan trending public Python repositories for lint and security issues, and publish the results as committed reports and a GitHub Pages site.

**Live reports:** https://ravimahey.github.io/engineering-automation/

---

## What runs and when

| Workflow | File | Schedule (UTC) | What it does | Commits |
| :--- | :--- | :--- | :--- | :--- |
| Daily Engineering Maintenance | `.github/workflows/daily-maintenance.yml` | 04:00 daily | Validates this repo, scans it for secrets, checks dependencies, runs tests, writes a maintenance report | `reports/daily-maintenance.md` |
| Trending Python Lint Scan | `.github/workflows/trending-lint.yml` | 05:00 daily | Lints trending public Python repos with ruff | `reports/linting/`, `docs/` |
| Trending Python Security Scan | `.github/workflows/security-scan.yml` | 06:00 daily | Runs Bandit and Semgrep (OWASP rules) on trending public Python repos | `reports/security/`, `docs/` |

The two trending scans run every day on today's trending repositories: the top 5 (or the number set by `repo_count`) most-starred recently created Python repos, selected as described in sections 2 and 3. Each run reports on that day's selection. The maintenance check covers this repository.

All three can also be started from the Actions tab (`workflow_dispatch`). The two trending workflows accept a `repo_count` input (default 5).

The two trending workflows share a concurrency group (`trending-reports-main`), so they never push at the same time. The maintenance workflow has its own group.

---

## 1. Daily maintenance (`daily-maintenance.yml`)

Runs on this repository itself.

1. **Validate** (`scripts/validate.py`): checks that required directories and files exist, that no temporary or cache files are present, that all YAML parses, and that each workflow declares explicit permissions, pins actions to full commit SHAs, sets a job timeout, and sets a concurrency group.
2. **Security and dependency check** (`scripts/security_check.py`): scans text files for credential patterns (AWS keys, GitHub tokens, private keys, generic secret assignments), checks `.gitignore` coverage, checks that `requirements.txt` pins versions, and looks up newer versions of each pinned package on PyPI. If PyPI is unreachable it falls back to an offline result.
3. **Tests**: `pytest tests/` with JUnit XML output.
4. **Report** (`scripts/generate_report.py`): combines the three results into `reports/daily-maintenance.md`, with an executive summary, findings, a dependency table and an audit history.
5. **Commit**: commits the report only when it changed, then pushes to `main`.

Each validation step runs with `continue-on-error`, so one failure does not stop the report. A final step fails the run if any check failed.

---

## 2. Trending Python lint (`trending-lint.yml`)

### How repos are chosen
GitHub has no public trending API, so selection uses a proxy: the most-starred Python repositories created in the last 30 days with more than 100 stars, excluding archived repos. Repos listed in `scripts/lint_exclude.txt` are skipped. The first N (default 5) are scanned.

Selection is done by `scripts/select_trending_python.sh` with the `gh` CLI.

### How each repo is linted
`scripts/lint_repo.sh` does the following for each repo:

- Clones the repo shallow (`--depth 1`) into a temporary folder.
- Runs `ruff check --isolated --output-format json .` with ruff pinned to 0.17.7. `--isolated` ignores the repo's own ruff configuration, so every repo is judged by the same rules.
- Saves the raw JSON and a `.name` file to `reports/linting/raw/<date>/`.

Nothing from the scanned repo is installed, built or executed. Only source files are read.

### What is committed
`scripts/lint_trending_report.py` builds three files from the raw output:

- `reports/linting/<date>-trending-python.md`: a summary table, then up to 200 issues per repo.
- `reports/linting/<date>-trending-python.html`: a self-contained page, up to 500 issues per repo.
- `reports/linting/<date>-trending-python.json`: a summary and every issue, with file, line, column, rule and message.

The raw ruff JSON stays in `reports/linting/raw/<date>/` so the reports can be rebuilt later.

---

## 3. Trending Python security scan (`security-scan.yml`)

### What it checks
Two tools run on each repo, with the same selection and the same clone-only safety rules:

- **Bandit 1.9.4**: Python security linter. Runs all of its tests with `bandit -r .`. Findings are mapped to CWE IDs where Bandit provides them.
- **Semgrep 1.189.0**: runs only the `p/owasp-top-ten` rule pack, with metrics off. Repo-supplied Semgrep config is never used.

The per-repo script is `scripts/security_repo.sh`. The orchestrator is `scripts/scan_security_trending.sh`.

### What is committed
`scripts/lint_security_report.py` writes:

- `reports/security/<date>-security-scan.md`: a summary table (total, High, Medium, Low, top rules) and findings per repo, up to 300 per repo.
- `reports/security/<date>-security-scan.html`: the same data, up to 500 per repo.
- `reports/security/<date>-security-scan.json`: normalized findings from both tools, with severity, rule, file, line, CWE and OWASP labels where the rule provides them.
- `reports/security/security-raw/<date>/`: the raw Bandit and Semgrep JSON per repo.

Severity mapping: Bandit HIGH/MEDIUM/LOW is kept as is. Semgrep ERROR maps to HIGH, WARNING to MEDIUM, and INFO to LOW.

**These are static-analysis hints for review, not confirmed vulnerabilities.** Many Bandit findings are in test code (for example `assert` statements, rule `B101`).

### Known issue: scan output can quote scanned code
The reports copy messages and, in the raw files, source snippets from the scanned repos. A repo that contains a real hardcoded credential would have that value copied into the committed reports and the public Pages site. The current findings only quote test placeholders such as `app-password-for-test`. The daily maintenance secret scan flags those strings, so its test `test_no_secrets_in_repository` currently fails. See *Known gaps* below.

---

## 4. GitHub Pages site (`docs/`)

`scripts/build_site.py` runs in both trending workflows before they commit. It:

- Copies each day's HTML, Markdown and JSON reports into `docs/reports/linting/` and `docs/reports/security/`. Raw scanner output is not copied.
- Writes `docs/index.html` with the latest lint and security summary tables and links to every day's reports.
- Adds `docs/.nojekyll` so GitHub Pages serves the files as they are.

Pages serves from `/docs` on `main`.

---

## Repository layout

```
.github/workflows/
  daily-maintenance.yml      maintenance for this repo
  trending-lint.yml          lint scan of trending Python repos
  security-scan.yml          security scan of trending Python repos
scripts/
  validate.py                repo and workflow checks
  security_check.py          secret scan, .gitignore policy, PyPI update check
  generate_report.py         builds reports/daily-maintenance.md
  select_trending_python.sh  picks trending repos (gh API)
  lint_repo.sh               clones and lints one repo with ruff
  lint_trending_report.py    builds the lint Markdown, HTML and JSON
  scan_trending_python.sh    runs the lint pipeline for the selected repos
  security_repo.sh           clones and runs Bandit and Semgrep on one repo
  lint_security_report.py    builds the security Markdown, HTML and JSON
  scan_security_trending.sh  runs the security pipeline for the selected repos
  build_site.py              builds docs/ for GitHub Pages
  lint_exclude.txt           repos skipped by the trending scans
tests/                       pytest tests for the maintenance scripts
reports/                     committed reports (see above)
docs/                        GitHub Pages site (generated)
requirements.txt             PyYAML and pytest, used by the maintenance workflow
.gitattributes               keeps shell, YAML and Python files LF
```

---

## Run it yourself

Trending scans need `gh` logged in (`gh auth login`), with ruff and Bandit installed. Semgrep does not run on Windows, so run the security scan on Linux or macOS, or in Actions.

```bash
# Maintenance checks
python scripts/validate.py --json-out reports/validation_results.json
python scripts/security_check.py --json-out reports/security_results.json
pytest tests/ -v

# Trending lint (writes reports/linting/)
bash scripts/scan_trending_python.sh 5 reports/linting

# Trending security (writes reports/security/)
bash scripts/scan_security_trending.sh 5 reports/security

# Rebuild the Pages site from the committed reports
python scripts/build_site.py
```

---

## Permissions, security and identity

- Each workflow requests only `contents: write`, the minimum needed to push its output.
- Third-party actions are pinned to full commit SHAs.
- Scanned repositories are only cloned and read. Nothing from them is installed or run.
- Commits use the same git identity as the maintenance workflow.
- Scans read public repositories only, and nothing is posted back to them.

---

## Known gaps

- **Secret scan fails on the scan reports.** See section 3. `test_no_secrets_in_repository` fails because the security reports quote test placeholders. The fix needs a decision: redact quoted values and source snippets in the reports, exclude generated scan output from the secret scan, or both. Removing the strings from git history would also require rewriting history.
- **Trending is a proxy.** GitHub has no trending API, so repos are chosen by star count among recently created Python projects.
- **Only Python is scanned.** Other languages are skipped, because building or installing them would run code from those repos.
- **Excluded repos.** `scripts/lint_exclude.txt` currently excludes `Hut-hzf/ung220z-tool`, whose description is a device credential-extraction tool.
- **Lint rule set.** Ruff runs its default rules at version 0.17.7 in isolated mode. Results change if the pin changes.
- **Semgrep OWASP labels.** The OWASP column is filled only when a rule provides OWASP metadata. Not every rule does.
- **No comments on other repos.** The scans only produce reports. Posting comments on scanned repos is not implemented.
- **Truncated Markdown.** Markdown caps each repo at 300 security findings and 200 lint issues. The JSON has every finding.
- **Maintenance JSON not kept.** The maintenance workflow commits only `reports/daily-maintenance.md`. Its JSON intermediates are not kept.
- **Node 20 warning.** The pinned `actions/checkout` and `actions/setup-python` run on Node 20, which GitHub has deprecated. The pins need updating before Node 20 is removed.

---

## Verification status

- The three workflows were run manually in GitHub Actions and succeeded after fixes. Their scheduled runs had not fired at the time of writing.
- The GitHub Pages site builds and serves the reports.
- `validate.py` passes on this repository.
- The pytest suite runs; `test_no_secrets_in_repository` currently fails for the reason in *Known gaps*.

Check the latest runs in the Actions tab and the latest reports on the Pages site.
