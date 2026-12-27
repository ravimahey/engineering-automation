# Trending Python Repos: Static Security Scan (2026-12-27)

Static analysis with Bandit 1.9.4 (all tests) and Semgrep 1.189.0 with p/owasp-top-ten. Results are hints for review, not confirmed vulnerabilities. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Total | High | Medium | Low | Top rules |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [21ar/open-ui](https://github.com/21ar/open-ui) | 4 | 1 | 3 | 0 | `B324` (1), `github-actions-mutable-action-tag` (1), `insecure-hash-algorithm-sha1` (1), `B104` (1) |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 74 | 0 | 21 | 53 | `B603` (26), `B404` (10), `B607` (10), `B310` (9), `github-actions-mutable-action-tag` (7) |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 4 | 0 | 4 | 0 | `github-actions-mutable-action-tag` (4) |
| [codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron) | 20847 | 5 | 285 | 20557 | `B101` (19450), `B105` (306), `B603` (189), `B106` (189), `B110` (127) |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 10321 | 3 | 46 | 10272 | `B101` (9980), `B603` (125), `B607` (54), `B404` (53), `B104` (30) |

## Details

### 21ar/open-ui

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| HIGH | bandit | `B324` | `tools/build.py` | 73 | CWE-327 |  | Use of weak SHA1 hash for security. Consider usedforsecurity=False |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/catalog.yml` | 20 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `tools/build.py` | 73 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| MEDIUM | bandit | `B104` | `tools/serve.py` | 37 | CWE-605 |  | Possible binding to all interfaces. |

### 51bodila/all-uncensored-ai

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci-macos.yml` | 26 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci-macos.yml` | 28 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 40 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 42 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/e2e.yml` | 57 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/update-models.yml` | 20 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/update-models.yml` | 22 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | bandit | `B310` | `scripts/update_models.py` | 99 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `scripts/update_models.py` | 228 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B104` | `tests/test_features_ollama.py` | 68 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B310` | `uai/fit.py` | 393 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `uai/grokbot.py` | 468 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B103` | `uai/grokbot.py` | 482 | CWE-732 |  | Chmod setting a permissive mask 0o755 on file (NOT PARSED). |
| MEDIUM | semgrep | `insecure-file-permissions` | `uai/grokbot.py` | 482 | CWE-276 | A01:2021 - Broken Access Control; A01:2025 - Broken Access Control | These permissions `0o755` are widely permissive and grant access to more people than may be necessary. A good default is `0o644` which gives read and write access to yourself and read access to everyone else. |
| MEDIUM | bandit | `B310` | `uai/kv.py` | 223 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `uai/kv.py` | 241 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B104` | `uai/ollama.py` | 68 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B310` | `uai/ollama.py` | 274 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `uai/phone.py` | 189 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | semgrep | `insecure-file-permissions` | `uai/state.py` | 46 | CWE-276 | A01:2021 - Broken Access Control; A01:2025 - Broken Access Control | These permissions `0o700` are widely permissive and grant access to more people than may be necessary. A good default is `0o644` which gives read and write access to yourself and read access to everyone else. |
| MEDIUM | bandit | `B310` | `uai/update.py` | 32 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| LOW | bandit | `B404` | `scripts/charts/make_charts.py` | 22 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/charts/make_charts.py` | 253 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B311` | `scripts/update_models.py` | 242 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B404` | `tests/test_cli.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_cli.py` | 37 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `uai/chat.py` | 3 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B404` | `uai/code.py` | 10 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `uai/code.py` | 69 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `uai/detect.py` | 18 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `uai/detect.py` | 69 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `uai/detect.py` | 144 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `uai/detect.py` | 172 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `uai/grokbot.py` | 25 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B110` | `uai/grokbot.py` | 104 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 111 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 111 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 351 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 351 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 368 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 368 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 388 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 388 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/grokbot.py` | 408 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/grokbot.py` | 411 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/grokbot.py` | 414 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/grokbot.py` | 514 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 796 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 796 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 797 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 797 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/grokbot.py` | 801 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/grokbot.py` | 801 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `uai/modelfile.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `uai/modelfile.py` | 95 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B112` | `uai/models.py` | 558 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B404` | `uai/ollama.py` | 14 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `uai/ollama.py` | 189 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/ollama.py` | 219 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/ollama.py` | 219 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/ollama.py` | 281 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/ollama.py` | 369 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `uai/ollama.py` | 386 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `uai/ollama.py` | 386 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/ollama.py` | 427 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/ollama.py` | 483 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `uai/ollama.py` | 579 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `uai/remove.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `uai/remove.py` | 79 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B605` | `uai/ui.py` | 48 | CWE-78 |  | Starting a process with a shell: Seems safe, but may be changed in the future, consider rewriting without shell |
| LOW | bandit | `B607` | `uai/ui.py` | 48 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B110` | `uai/ui.py` | 49 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `uai/ui.py` | 327 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `uai/ui.py` | 333 | CWE-78 |  | subprocess call - check for execution of untrusted input. |

### RitOnchain/awesome-claude-trading

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 18 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 19 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 34 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 36 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |

### codeWithNitish01/OpenUltron

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| HIGH | semgrep | `run-shell-injection` | `.github/workflows/desktop.yml` | 435 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". |
| HIGH | semgrep | `run-shell-injection` | `.github/workflows/desktop.yml` | 542 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". |
| HIGH | semgrep | `react-insecure-request` | `frontend/src/lib/api.ts` | 264 | CWE-319 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Unencrypted request over HTTP detected. |
| HIGH | semgrep | `subprocess-shell-true` | `src/ultron/security/subprocess_sandbox.py` | 116 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Found 'subprocess' function 'Popen' with 'shell=True'. This is dangerous because this call will spawn the command using a shell process. Doing so propagates current shell settings and variables, which makes it much easier for a malicious actor to execute commands. Use 'shell=False' instead. |
| HIGH | semgrep | `subprocess-shell-true` | `src/ultron/tools/shell_exec.py` | 182 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Found 'subprocess' function 'run' with 'shell=True'. This is dangerous because this call will spawn the command using a shell process. Doing so propagates current shell settings and variables, which makes it much easier for a malicious actor to execute commands. Use 'shell=False' instead. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/autotag.yml` | 16 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/bash-tests.yml` | 19 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 30 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 33 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 38 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 59 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 62 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 67 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 70 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 80 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 107 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 131 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 134 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 139 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 166 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 205 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 208 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 213 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/claude-issues.yml` | 45 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/claude-issues.yml` | 49 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/claude-review.yml` | 44 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/claude-review.yml` | 54 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 41 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 44 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 56 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 61 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 68 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 116 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 126 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 141 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 157 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 160 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 260 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 384 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 389 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 394 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 562 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docker-validation.yml` | 31 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docker-validation.yml` | 75 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docs.yml` | 31 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docs.yml` | 34 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docs.yml` | 39 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docs.yml` | 49 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/docs.yml` | 63 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/frontend.yml` | 27 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/frontend.yml` | 29 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/installer-integration.yml` | 42 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/installer-integration.yml` | 93 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pypi-publish.yml` | 46 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pypi-publish.yml` | 51 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pypi-publish.yml` | 54 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 17 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 18 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 31 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 34 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 43 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 63 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 66 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 69 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 70 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 98 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 112 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security-sast.yml` | 134 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/track-clones.yml` | 16 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `exported_activity` | `android/src-tauri/gen/android/app/src/main/AndroidManifest.xml` | 35 | CWE-926 | A5:2021 Security Misconfiguration | The application exports an activity. Any application on the device can launch the exported activity which may compromise the integrity of your application or its data.  Ensure that any exported activities do not have privileged access to your application's control plane. |
| MEDIUM | semgrep | `wildcard-postmessage-configuration` | `frontend/src/components/VisionMode.tsx` | 255 | CWE-345 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software or Data Integrity Failures | The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message. |
| MEDIUM | semgrep | `wildcard-postmessage-configuration` | `frontend/src/pages/UltronPage.tsx` | 685 | CWE-345 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software or Data Integrity Failures | The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message. |
| MEDIUM | bandit | `B615` | `scripts/pearl/model_converter.py` | 178 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in snapshot_download() |
| MEDIUM | bandit | `B310` | `scripts/regress.py` | 62 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `scripts/regress.py` | 160 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B608` | `src/ultron/agents/deep_research.py` | 46 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B104` | `src/ultron/agents/hybrid/_openai_retry.py` | 139 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B310` | `src/ultron/agents/hybrid/advisors.py` | 83 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/ultron/agents/hybrid/conductor.py` | 179 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `src/ultron/agents/hybrid/minions.py` | 619 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B608` | `src/ultron/agents/manager.py` | 279 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/agents/manager.py` | 508 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B102` | `src/ultron/agents/rlm_repl.py` | 218 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B310` | `src/ultron/cli/_version_check.py` | 194 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/cli/ask.py` | 1085 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Using complexity-suggested max_tokens=%d (model=%s)" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | bandit | `B104` | `src/ultron/cli/doctor_cmd.py` | 908 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B310` | `src/ultron/cli/gui_cmd.py` | 387 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/ultron/cli/mine_cmd.py` | 95 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/ultron/cli/mine_cmd.py` | 103 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/ultron/cli/mine_cmd.py` | 114 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/ultron/cli/mine_cmd.py` | 129 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B615` | `src/ultron/cli/model.py` | 306 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in snapshot_download() |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/cli/serve.py` | 772 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Credentials loaded — %s" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/apple_calendar.py` | 111 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B314` | `src/ultron/connectors/apple_health.py` | 205 | CWE-20 |  | Using xml.etree.ElementTree.iterparse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.iterparse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/apple_notes.py` | 208 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/connectors/google_auth.py` | 89 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Refreshed Google access token (expires_in=%s)" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/hybrid_search.py` | 384 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/hybrid_search.py` | 423 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/hybrid_search.py` | 596 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/hybrid_search.py` | 635 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/hybrid_search.py` | 724 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/hybrid_search.py` | 742 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B314` | `src/ultron/connectors/news_rss.py` | 235 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/connectors/slack_connector.py` | 403 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Slack sync rejected token: %s" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/store.py` | 419 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/connectors/store.py` | 537 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `src/ultron/connectors/whatsapp.py` | 280 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| MEDIUM | bandit | `B104` | `src/ultron/core/config.py` | 1504 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B307` | `src/ultron/core/config.py` | 1910 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B608` | `src/ultron/core/config.py` | 2292 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/core/credentials.py` | 123 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Could not preserve malformed credential file %s" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/core/credentials.py` | 128 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Malformed credential file moved to %s; starting with an empty store" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/engine/ollama.py` | 263 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Dropping Qwen3 control-token tool call %s(%r)" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/engine/ollama.py` | 477 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Dropping Qwen3 control-token tool call %s(%r)" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | bandit | `B608` | `src/ultron/evals/comparison/third_party.py` | 163 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/adp.py` | 150 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/ama_bench.py` | 121 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/deepplanning.py` | 117 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/frames.py` | 50 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/gaia.py` | 70 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in snapshot_download() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/gaia.py` | 79 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/generalthoughts.py` | 61 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/gpqa.py` | 46 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/hle.py` | 43 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/lifelong_agent.py` | 312 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/lifelong_agent.py` | 316 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/livecodebench.py` | 103 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/liveresearchbench.py` | 103 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/loghub.py` | 112 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in snapshot_download() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/math500.py` | 42 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/mmlu_pro.py` | 45 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/natural_reasoning.py` | 42 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/paperarena.py` | 88 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in snapshot_download() |
| MEDIUM | bandit | `B108` | `src/ultron/evals/datasets/security_scanner.py` | 851 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/simpleqa.py` | 44 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/supergpqa.py` | 45 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/swebench.py` | 90 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/swefficiency.py` | 82 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/terminalbench.py` | 51 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/toolorchestra.py` | 116 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B310` | `src/ultron/evals/datasets/webchorearena.py` | 128 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/ultron/evals/datasets/webchorearena.py` | 142 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B615` | `src/ultron/evals/datasets/wildchat.py` | 37 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in load_dataset() |
| MEDIUM | bandit | `B608` | `src/ultron/evals/environments/lifelong_agent_env.py` | 407 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/evals/environments/lifelong_agent_env.py` | 464 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/evals/environments/lifelong_agent_env.py` | 1081 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/evals/environments/lifelong_agent_env.py` | 1094 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B307` | `src/ultron/evals/execution/webchorearena_env.py` | 397 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B307` | `src/ultron/evals/execution/webchorearena_env.py` | 432 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/coding_assistant.py` | 93 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/coding_assistant.py` | 101 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/coding_task.py` | 53 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/coding_task.py` | 68 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/coding_task.py` | 81 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/coding_task.py` | 86 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B608` | `src/ultron/evals/scorers/lifelong_agent_scorer.py` | 453 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/evals/scorers/lifelong_agent_scorer.py` | 473 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B102` | `src/ultron/evals/scorers/pinchbench.py` | 391 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B104` | `src/ultron/first_run.py` | 227 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `src/ultron/first_run.py` | 247 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B615` | `src/ultron/learning/intelligence/grpo_trainer.py` | 175 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `src/ultron/learning/intelligence/grpo_trainer.py` | 179 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `src/ultron/learning/intelligence/grpo_trainer.py` | 206 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `src/ultron/learning/intelligence/orchestrator/policy_model.py` | 93 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `src/ultron/learning/intelligence/orchestrator/policy_model.py` | 113 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `src/ultron/learning/training/lora.py` | 266 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `src/ultron/learning/training/lora.py` | 305 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B104` | `src/ultron/mining/_docker.py` | 294 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `src/ultron/mining/_docker.py` | 314 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `src/ultron/mining/cpu_pearl.py` | 169 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | semgrep | `python-logger-credential-disclosure` | `src/ultron/security/boundary.py` | 100 | CWE-532 | A09:2021 - Security Logging and Monitoring Failures; A09:2025 - Security Logging & Alerting Failures | Detected a python logger call with a potential hardcoded secret "Secrets/PII detected in outbound content to %s" being logged. This may lead to secret credentials being exposed. Make sure that the logger is not logging  sensitive information. |
| MEDIUM | bandit | `B104` | `src/ultron/security/data_boundary_audit.py` | 1353 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B608` | `src/ultron/server/connectors_router.py` | 154 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/server/connectors_router.py` | 947 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B108` | `src/ultron/server/pc_control.py` | 404 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B608` | `src/ultron/telemetry/aggregator.py` | 149 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/telemetry/aggregator.py` | 203 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/telemetry/aggregator.py` | 302 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/telemetry/aggregator.py` | 434 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `src/ultron/telemetry/aggregator.py` | 466 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B108` | `src/ultron/tools/code_interpreter_docker.py` | 95 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B307` | `src/ultron/tools/repl.py` | 330 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B102` | `src/ultron/tools/repl.py` | 336 | CWE-78 |  | Use of exec detected. |
| MEDIUM | bandit | `B608` | `src/ultron/tools/scan_chunks.py` | 129 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B314` | `src/ultron/tools/storage/ingest.py` | 164 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B608` | `src/ultron/traces/store.py` | 258 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B104` | `src/ultron/ultron_desktop.py` | 200 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/agents/test_claude_code.py` | 192 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_digest_store.py` | 16 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_digest_store.py` | 40 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_digest_store.py` | 66 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B307` | `tests/agents/test_native_openhands.py` | 45 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B307` | `tests/agents/test_native_openhands.py` | 78 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B108` | `tests/agents/test_native_openhands_json_tools.py` | 31 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_native_openhands_json_tools.py` | 43 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_native_openhands_json_tools.py` | 91 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_native_openhands_json_tools.py` | 105 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B307` | `tests/agents/test_native_react.py` | 40 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B108` | `tests/agents/test_openhands.py` | 51 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/agents/test_openhands.py` | 52 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B307` | `tests/agents/test_orchestrator.py` | 40 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B307` | `tests/agents/test_rlm.py` | 37 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B108` | `tests/agents/test_toolorchestra_security.py` | 174 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/channels/test_tier1_gmail.py` | 154 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/channels/test_tier1_gmail.py` | 156 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/channels/test_tier1_gmail.py` | 159 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/channels/test_tier1_gmail.py` | 161 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/channels/test_whatsapp_baileys.py` | 56 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/channels/test_whatsapp_baileys.py` | 60 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_daemon_identity.py` | 144 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_daemon_identity.py` | 145 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_daemon_identity.py` | 153 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_doctor_cmd.py` | 45 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_doctor_cmd.py` | 69 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_doctor_cmd.py` | 120 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/cli/test_doctor_cmd.py` | 473 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/cli/test_doctor_cmd.py` | 519 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/cli/test_doctor_cmd.py` | 522 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/cli/test_doctor_cmd.py` | 554 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_doctor_cmd.py` | 588 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/cli/test_doctor_cmd.py` | 722 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/cli/test_doctor_cmd.py` | 723 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/cli/test_doctor_cmd.py` | 750 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/cli/test_scan_data_boundaries.py` | 180 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/cli/test_self_update.py` | 30 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_skill_cmd.py` | 168 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/cli/test_skill_cmd.py` | 176 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B608` | `tests/connectors/test_apple_contacts.py` | 552 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B108` | `tests/connectors/test_connector_health.py` | 93 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/connectors/test_imap.py` | 246 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/connectors/test_imap.py` | 246 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/core/test_config.py` | 484 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/core/test_config.py` | 487 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/core/test_config.py` | 503 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/core/test_config.py` | 561 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/core/test_config.py` | 565 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/core/test_skills_learning_config.py` | 26 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/core/test_skills_learning_config.py` | 32 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/deploy/test_deploy_auth.py` | 57 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/deploy/test_deploy_auth.py` | 58 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/deploy/test_render_blueprint.py` | 72 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/deploy/test_render_blueprint.py` | 81 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/deploy/test_render_blueprint.py` | 97 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/deploy/test_render_blueprint.py` | 108 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/deployment/test_docker.py` | 136 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/evals/comparison/test_cli_backend_dispatch.py` | 62 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/spec_search/test_models.py` | 526 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/spec_search/test_models.py` | 527 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/spec_search/test_multi_session.py` | 35 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/spec_search/test_multi_session.py` | 36 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/spec_search/test_session_store.py` | 40 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/spec_search/test_session_store.py` | 41 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/test_optimize_store.py` | 194 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/test_optimize_store.py` | 209 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/test_optimize_types.py` | 472 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/test_optimize_types.py` | 479 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/test_trial_runner.py` | 28 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/test_trial_runner.py` | 33 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/training/test_lora.py` | 61 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/learning/training/test_lora.py` | 78 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/mining/test_docker.py` | 66 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/mining/test_docker.py` | 141 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/mining/test_docker.py` | 185 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/security/test_data_boundary_audit.py` | 416 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/security/test_network_defaults.py` | 84 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/security/test_network_defaults.py` | 91 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/security/test_network_defaults.py` | 100 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/security/test_security_profiles.py` | 32 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/security/test_ssrf.py` | 67 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 21 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 35 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 47 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 61 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 69 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 85 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 93 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 109 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 117 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 131 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/skills/test_sources.py` | 139 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/templates/test_agent_templates.py` | 66 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/test_first_run.py` | 239 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_first_run.py` | 256 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_launcher.py` | 106 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B307` | `tests/test_orchestrator_learning/test_environment.py` | 40 | CWE-78 |  | Use of possibly insecure function - consider using safer ast.literal_eval. |
| MEDIUM | bandit | `B108` | `tests/tools/test_allowed_dirs_config.py` | 30 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/tools/test_db_query.py` | 246 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/tools/test_file_write.py` | 25 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/tools/test_storage_tools.py` | 170 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| LOW | bandit | `B311` | `examples/twitter_bot/slack_preview.py` | 125 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `examples/twitter_bot/slack_preview.py` | 204 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | semgrep | `npm-missing-minimum-release-age` | `frontend/.npmrc` | 1 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This .npmrc does not set a minimum release age or sets it too low. Newly published packages can be malicious or unstable. Add `min-release-age = 7` to wait 7 days before resolving newly published package versions. Added in: v11.10 Reference: https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/ |
| LOW | bandit | `B105` | `scripts/oauth_all.py` | 44 | CWE-259 |  | Possible hardcoded password: '' |
| LOW | bandit | `B404` | `scripts/oauth_all.py` | 227 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/oauth_all.py` | 233 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/oauth_all.py` | 233 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/regress.py` | 16 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/regress.py` | 37 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/regress.py` | 124 | CWE-78 |  | Starting a process with a partial executable path |

_20547 more findings in the JSON report._

### walidboulanouar/freefall

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `app/scripts/bench_pointer.py` | 52 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'run' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| HIGH | bandit | `B324` | `scripts/bench_speed.py` | 102 | CWE-327 |  | Use of weak SHA1 hash for security. Consider usedforsecurity=False |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `src/freefall/providers/chatgpt.py` | 602 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'run' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| MEDIUM | bandit | `B310` | `.github/scripts/pr_quality.py` | 629 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B610` | `scripts/bench_gate.py` | 65 | CWE-89 |  | Use of extra potential SQL attack vector. |
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `scripts/bench_speed.py` | 102 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| MEDIUM | bandit | `B108` | `scripts/bench_speed.py` | 1274 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B608` | `scripts/ci/check_msi.py` | 131 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `scripts/ci/check_msi.py` | 150 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B202` | `scripts/dmg_brain.py` | 474 | CWE-22 |  | Found tarfile.extractall(members=?) but couldn't identify the type of members. Check if the members were properly validated {'Other': 'members'}). |
| MEDIUM | bandit | `B104` | `src/freefall/server/__init__.py` | 375 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/test_chatgpt_provider.py` | 1396 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B103` | `tests/test_control_token.py` | 150 | CWE-732 |  | Chmod setting a permissive mask 0o755 on file (tmp). |
| MEDIUM | bandit | `B103` | `tests/test_doctor_data_folder.py` | 72 | CWE-732 |  | Chmod setting a permissive mask 0o755 on file (shared). |
| MEDIUM | bandit | `B104` | `tests/test_firstrun.py` | 282 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_firstrun.py` | 305 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_firstrun.py` | 307 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_firstrun.py` | 316 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B310` | `tests/test_loopback_http.py` | 73 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B104` | `tests/test_mcp_validation.py` | 46 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/test_model_connections.py` | 384 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/test_no_lan_sockets.py` | 175 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B108` | `tests/test_open_links.py` | 78 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_provider_warm.py` | 66 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 68 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 111 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 123 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 143 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 144 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 156 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 191 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 202 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 230 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 239 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 240 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 246 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 247 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 249 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 251 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 268 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 271 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 272 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_bind.py` | 316 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_remote_token.py` | 51 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_remote_token.py` | 70 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_serve_remote_token.py` | 76 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B104` | `tests/test_server.py` | 999 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B314` | `tests/test_windows_msi_installer.py` | 37 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B108` | `tests/ws_test_server.py` | 21 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| LOW | bandit | `B105` | `.github/scripts/pr_quality.py` | 122 | CWE-259 |  | Possible hardcoded password: '- **No keys in the description:** something in the description looks like an API key or token. Delete it, then rotate that key (revoke it and make a new one); GitHub keeps earlier versions of a description, so deleting it is not enough.' |
| LOW | bandit | `B404` | `app/scripts/bench_pointer.py` | 19 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `app/scripts/bench_pointer.py` | 52 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `clients/linux/fixtures/gtk_fixture.py` | 19 | CWE-259 |  | Possible hardcoded password: 'hunter2-not-for-the-model' |
| LOW | bandit | `B404` | `scripts/bench_gate.py` | 32 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B311` | `scripts/bench_gate.py` | 179 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B607` | `scripts/bench_gate.py` | 232 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/bench_gate.py` | 232 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/bench_gate.py` | 238 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/bench_gate.py` | 243 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/bench_gate.py` | 243 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/bench_speed.py` | 60 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B311` | `scripts/bench_speed.py` | 581 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `scripts/bench_speed.py` | 1006 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B603` | `scripts/bench_speed.py` | 1352 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/bench_speed.py` | 1373 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/bench_speed.py` | 1373 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/ci/check_msi.py` | 33 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/ci/check_msi.py` | 75 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/ci/check_msi.py` | 80 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/ci/gate.py` | 27 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/ci/gate.py` | 170 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/ci/gate.py` | 199 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/ci/gate.py` | 199 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/confirm_recall.py` | 34 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/confirm_recall.py` | 79 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/confirm_recall.py` | 79 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/confirm_recall.py` | 88 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/confirm_recall.py` | 88 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B606` | `scripts/confirm_recall.py` | 115 | CWE-78 |  | Starting a process without a shell. |
| LOW | bandit | `B404` | `scripts/dmg_brain.py` | 34 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 108 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 108 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 358 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 358 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 457 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 457 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 476 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 518 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 552 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 702 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 759 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 765 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 767 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 768 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 768 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B311` | `scripts/e2e/faults.py` | 142 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `scripts/e2e/faults.py` | 184 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B404` | `scripts/e2e/host.py` | 28 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/e2e/host.py` | 140 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/e2e/host.py` | 229 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/e2e/local.py` | 31 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/e2e/local.py` | 58 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/e2e/runner.py` | 53 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/e2e/runner.py` | 804 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/e2e/runner.py` | 804 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B606` | `scripts/e2e/runner.py` | 957 | CWE-78 |  | Starting a process without a shell. |
| LOW | bandit | `B105` | `scripts/e2e/simui.py` | 117 | CWE-259 |  | Possible hardcoded password: 'AXSecureTextField' |
| LOW | bandit | `B404` | `scripts/e2e/tart.py` | 28 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/e2e/tart.py` | 145 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/e2e/tart.py` | 175 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/latency_bench.py` | 42 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/latency_bench.py` | 112 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/latency_bench.py` | 112 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/latency_bench.py` | 195 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/latency_bench.py` | 276 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/latency_bench.py` | 276 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/planner_prompt_ab.py` | 32 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/planner_prompt_ab.py` | 60 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/planner_prompt_ab.py` | 60 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/planner_prompt_ab.py` | 266 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/planner_prompt_ab.py` | 266 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/planner_prompt_ab.py` | 269 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/planner_prompt_ab.py` | 269 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freefall/accounts.py` | 26 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/accounts.py` | 132 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freefall/act/ax.py` | 60 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/act/executor.py` | 184 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/act/focus.py` | 31 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/act/focus.py` | 123 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freefall/act/focus.py` | 288 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freefall/act/interrupt.py` | 109 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/act/interrupt_win.py` | 128 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/act/interrupt_win.py` | 139 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/audio/speech_worker.py` | 20 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/audio/speech_worker.py` | 78 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freefall/bench_live.py` | 34 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 99 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 99 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 100 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 100 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 238 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 238 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 240 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 240 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 697 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 697 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 1296 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 2458 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 2610 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 2644 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 2787 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B110` | `src/freefall/brain/loop.py` | 3818 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/cli.py` | 487 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/cli.py` | 490 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freefall/cli.py` | 1248 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B112` | `src/freefall/live/agent.py` | 534 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B110` | `src/freefall/live/agent.py` | 1158 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 223 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 274 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 430 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 436 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/openai.py` | 273 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/point/dexter.py` | 128 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/point/dexter.py` | 294 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/point/dexter.py` | 331 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/providers/chatgpt.py` | 44 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/providers/chatgpt.py` | 601 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freefall/providers/chatgpt.py` | 610 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B603` | `src/freefall/providers/chatgpt.py` | 628 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freefall/providers/chatgpt.py` | 858 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freefall/providers/chatgpt.py` | 875 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B311` | `src/freefall/providers/fake.py` | 40 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B105` | `src/freefall/providers/gemini_computer_use.py` | 122 | CWE-259 |  | Possible hardcoded password: 'delete' |
| LOW | bandit | `B110` | `src/freefall/providers/gemini_live.py` | 321 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/providers/gemini_live.py` | 387 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/providers/gemini_live.py` | 492 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B105` | `src/freefall/safety/gate.py` | 2491 | CWE-259 |  | Possible hardcoded password: '[ ._-]?' |
| LOW | bandit | `B105` | `src/freefall/server/__init__.py` | 80 | CWE-259 |  | Possible hardcoded password: 'FREEFALL_OWNER_TOKEN' |
| LOW | bandit | `B105` | `src/freefall/server/__init__.py` | 426 | CWE-259 |  | Possible hardcoded password: 'FREEFALL_MCP_TOKEN' |
| LOW | bandit | `B112` | `src/freefall/server/session.py` | 778 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 183 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 214 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 218 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 219 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 220 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 221 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 230 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B110` | `tests/e2e_macos/helpers/atspi_value.py` | 69 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `tests/e2e_macos/helpers/atspi_value.py` | 75 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `tests/gate_never_laxer_probe.py` | 26 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B311` | `tests/gate_never_laxer_probe.py` | 226 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B603` | `tests/gate_never_laxer_probe.py` | 272 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/gate_replay_cases.py` | 160 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 61 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 67 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 80 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 82 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 83 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 98 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 100 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 106 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 116 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 119 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 122 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 127 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 128 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 129 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 130 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 131 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 132 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 137 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 138 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 139 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `tests/test_accounts_timeout.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B101` | `tests/test_accounts_timeout.py` | 23 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts_timeout.py` | 24 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts_timeout.py` | 30 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts_timeout.py` | 31 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts_timeout.py` | 51 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts_timeout.py` | 52 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 39 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 40 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 59 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 65 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 66 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 67 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 68 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 70 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 71 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 115 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 116 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 117 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 118 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 124 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 133 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 138 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 139 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 142 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 148 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 149 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 150 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 157 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 167 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 168 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 169 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 174 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 183 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 184 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 185 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 190 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 191 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 193 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 194 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 196 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 197 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 202 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 204 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 205 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 210 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 211 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 215 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 216 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 241 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 242 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 243 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 244 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 245 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 262 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 263 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 288 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 289 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 290 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 291 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 301 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 303 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 306 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 319 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 321 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 323 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 325 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act.py` | 327 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 47 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 48 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 49 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 50 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 69 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 70 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 89 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 97 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_batch_cap.py` | 116 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 71 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 72 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 73 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 74 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 75 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 82 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 83 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 85 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 91 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_act_or_wait.py` | 93 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |

_10021 more findings in the JSON report._

