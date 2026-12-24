# Trending Python Repos: Static Security Scan (2026-12-24)

Static analysis with Bandit 1.9.4 (all tests) and Semgrep 1.189.0 with p/owasp-top-ten. Results are hints for review, not confirmed vulnerabilities. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Total | High | Medium | Low | Top rules |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 73 | 0 | 21 | 52 | `B603` (25), `B404` (10), `B607` (10), `B310` (9), `github-actions-mutable-action-tag` (7) |
| [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | 315 | 3 | 83 | 229 | `B603` (96), `B101` (54), `B404` (42), `github-actions-mutable-action-tag` (30), `B310` (28) |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 7 | 0 | 5 | 2 | `B615` (3), `B314` (2), `B405` (2) |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 47 | 0 | 1 | 46 | `B105` (23), `B106` (9), `B404` (4), `B603` (4), `dependabot-missing-cooldown` (2) |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 5653 | 1 | 9 | 5643 | `B101` (5497), `B603` (57), `B404` (28), `B607` (24), `B110` (17) |

## Details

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
| LOW | bandit | `B404` | `uai/code.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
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

### ACE-Music/ACE-Music-V1-Flash

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `src/tools/build_desktop.py` | 76 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'run' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `src/tools/build_desktop.py` | 158 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'run' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| HIGH | bandit | `B202` | `src/tools/install_causal_conv1d_rocm_win.py` | 153 | CWE-22 |  | tarfile.extractall used without any validation. Please check and discard dangerous members. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cpp.yml` | 44 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cpp.yml` | 72 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cpp.yml` | 73 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cpp.yml` | 80 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cpp.yml` | 124 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cpp.yml` | 137 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 42 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 57 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 91 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 92 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 100 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 107 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 131 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 175 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 184 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 270 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 281 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 292 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 299 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 307 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 315 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 323 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 332 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 357 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/desktop.yml` | 365 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pages.yml` | 34 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pages.yml` | 35 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pages.yml` | 46 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/pages.yml` | 62 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | bandit | `B615` | `acemusic/backend/mlx/dit.py` | 268 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/pytorch/audio_tokenizer.py` | 78 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/pytorch/dit.py` | 142 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/pytorch/lm.py` | 259 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/pytorch/lm_nanovllm.py` | 97 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/pytorch/lm_reduce_drafter.py` | 39 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/pytorch/lm_transformers.py` | 336 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step10/mlx.py` | 268 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step10/pipeline.py` | 126 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step10/pipeline.py` | 129 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/audio.py` | 143 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/audio.py` | 144 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/lm.py` | 171 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/lm.py` | 308 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/mlx.py` | 107 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/weights.py` | 94 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/backend/step15/weights.py` | 95 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `acemusic/cover/sheetsage2_runner.py` | 152 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `src/cpp/ci/windows/action.yml` | 6 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | bandit | `B310` | `src/tests/cli/profile.py` | 119 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/profile.py` | 224 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/real_additional.py` | 69 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/real_additional.py` | 119 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/real_additional.py` | 142 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/real_service.py` | 37 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/real_service.py` | 136 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B314` | `src/tests/cli/score_export.py` | 131 | CWE-20 |  | Using xml.etree.ElementTree.parse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.parse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B314` | `src/tests/cli/score_export.py` | 149 | CWE-20 |  | Using xml.etree.ElementTree.parse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.parse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 128 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 149 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 185 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 371 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 555 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 570 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 587 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 691 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 695 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 734 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 848 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 1102 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 1108 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 1443 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tests/cli/service.py` | 1523 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `src/tests/test_audiocpp.py` | 119 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B615` | `src/tests/test_lm_nanovllm.py` | 861 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B108` | `src/tests/test_track_tools.py` | 92 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `src/tests/test_track_tools.py` | 103 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `src/tools/audiocpp/index_gguf.py` | 36 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tools/audiocpp/install.py` | 186 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tools/audiocpp/write_rankings.py` | 38 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tools/install_causal_conv1d_rocm_win.py` | 55 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tools/install_causal_conv1d_rocm_win.py` | 66 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/tools/sdcpp/write_catalog.py` | 38 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | semgrep | `plaintext-http-link` | `src/web/index.html` | 26 | CWE-319 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | This link points to a plaintext HTTP URL. Prefer an encrypted HTTPS URL if possible. |
| LOW | bandit | `B404` | `acemusic/audio_output.py` | 5 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/audio_output.py` | 88 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `acemusic/backend/__init__.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/backend/__init__.py` | 254 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `acemusic/backend/audio_ipc.py` | 52 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `acemusic/backend/audio_ipc.py` | 58 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `acemusic/backend/audio_ipc.py` | 148 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `acemusic/backend/audio_ipc.py` | 178 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `acemusic/backend/audiocpp.py` | 19 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/backend/audiocpp.py` | 242 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `acemusic/backend/cpp/engine.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/backend/cpp/engine.py` | 65 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `acemusic/backend/pytorch/lm_loop_rocm.py` | 155 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/pytorch/musa/audio_decoder.py` | 82 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/pytorch/musa/dit.py` | 101 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B110` | `acemusic/backend/pytorch/musa/dit.py` | 803 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B101` | `acemusic/backend/pytorch/musa/triton_dit_ops_v3.py` | 608 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/pytorch/musa/triton_dit_ops_v3.py` | 627 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B110` | `acemusic/backend/pytorch/residency.py` | 594 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B101` | `acemusic/backend/step10/attention.py` | 59 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/lyric_encoder.py` | 45 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/lyric_encoder.py` | 58 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/lyric_encoder.py` | 104 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/lyric_encoder.py` | 105 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/lyric_encoder.py` | 107 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/lyric_encoder.py` | 193 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/music_vocoder.py` | 182 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `acemusic/backend/step10/music_vocoder.py` | 367 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B311` | `acemusic/backend/step10/pipeline.py` | 63 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B404` | `acemusic/cover/library.py` | 14 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/cover/library.py` | 82 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `acemusic/cover/library.py` | 126 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `acemusic/cover/sheetsage2_runner.py` | 22 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `acemusic/cover/sheetsage2_runner.py` | 108 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `acemusic/cover/sheetsage2_runner.py` | 108 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `acemusic/engine.py` | 15 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/engine.py` | 828 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `acemusic/engine.py` | 953 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `acemusic/host/accelerator.py` | 89 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `acemusic/host/hardware.py` | 7 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/host/hardware.py` | 15 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `acemusic/host/worker_startup.py` | 7 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/host/worker_startup.py` | 45 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `acemusic/lm/conditions.py` | 10 | CWE-259 |  | Possible hardcoded password: 'Generate audio semantic tokens based on the given conditions:' |
| LOW | bandit | `B110` | `acemusic/pipeline.py` | 446 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `acemusic/process.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/process.py` | 36 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `acemusic/profile/device.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `acemusic/profile/device.py` | 81 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `docs/images/figures.py` | 480 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | semgrep | `uv-missing-dependency-cooldown` | `pyproject.toml` | 116 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This pyproject.toml configures uv but does not set a dependency cooldown. Newly published packages can be malicious or unstable. Add `exclude-newer = "7 days"` under `[tool.uv]` to wait 7 days before resolving newly published package versions. Added in: 0.9.17 Reference: https://docs.astral.sh/uv/concepts/resolution/#dependency-cooldowns |
| LOW | bandit | `B404` | `src/cpp/ci/build.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/cpp/ci/build.py` | 13 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/cpp/ci/build.py` | 13 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/cpp/ci/build.py` | 32 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/cpp/ci/build.py` | 32 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/cpp/ci/build.py` | 46 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/cpp/ci/build.py` | 46 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/compatibility.py` | 21 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/compatibility.py` | 250 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/compatibility.py` | 496 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/compatibility.py` | 584 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/compatibility.py` | 646 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/cli/fake_engine.py` | 180 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/fake_engine.py` | 187 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tests/cli/http_parity.py` | 19 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/http_parity.py` | 96 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/http_parity.py` | 112 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/http_parity.py` | 869 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/profile.py` | 11 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/profile.py` | 112 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/profile.py` | 145 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/profile_export.py` | 13 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/profile_export.py` | 30 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/proxy_parity.py` | 7 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/proxy_parity.py` | 63 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/real_additional.py` | 13 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/real_additional.py` | 44 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 95 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 96 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 104 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 122 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 139 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 143 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 144 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 152 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_additional.py` | 154 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tests/cli/real_service.py` | 10 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/real_service.py` | 55 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 66 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B603` | `src/tests/cli/real_service.py` | 71 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 90 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 92 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 112 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 114 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 163 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 164 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 167 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 174 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 175 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 182 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/real_service.py` | 193 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tests/cli/score_export.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B405` | `src/tests/cli/score_export.py` | 13 | CWE-20 |  | Using xml.etree.ElementTree to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. |
| LOW | bandit | `B603` | `src/tests/cli/score_export.py` | 45 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/service.py` | 16 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 53 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 95 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 406 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 458 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 477 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1016 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1199 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1242 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1254 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1259 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1359 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1375 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1387 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1401 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1463 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1483 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tests/cli/service.py` | 1499 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tests/cli/service.py` | 1499 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/service_proxy.py` | 13 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/service_proxy.py` | 63 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/cli/startup_terminal.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/cli/startup_terminal.py` | 31 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 49 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 51 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 52 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 53 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 54 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 56 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/cli/startup_terminal.py` | 57 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tests/cli/terminal.py` | 16 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B105` | `src/tests/cli/terminal.py` | 44 | CWE-259 |  | Possible hardcoded password: '' |
| LOW | bandit | `B105` | `src/tests/cli/terminal.py` | 46 | CWE-259 |  | Possible hardcoded password: ' ' |
| LOW | bandit | `B603` | `src/tests/cli/terminal.py` | 147 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/test_backends.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/test_backends.py` | 124 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 7 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 8 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 12 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 13 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 17 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 18 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/tests/test_conditions.py` | 25 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tests/test_cpp_ci.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/tests/test_cpp_ci.py` | 21 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tests/test_cpp_ci.py` | 21 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tests/test_cpp_ci.py` | 45 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tests/test_cpp_ci.py` | 45 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tests/test_cpp_ci.py` | 46 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tests/test_cpp_ci.py` | 46 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/test_engine_boundary.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/test_engine_boundary.py` | 33 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/test_lm_engine_dead.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/test_lm_engine_dead.py` | 90 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_lm_engine_dead.py` | 109 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/test_native_archive.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/tests/test_native_archive.py` | 34 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 34 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 55 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 85 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 90 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tests/test_native_archive.py` | 117 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 117 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 136 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 166 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_native_archive.py` | 174 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/test_runtime_install.py` | 12 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 138 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 179 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 215 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 229 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 261 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 273 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tests/test_runtime_install.py` | 281 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tests/test_studio_cancel.py` | 12 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tests/test_studio_cancel.py` | 110 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tests/test_track_tools.py` | 345 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tests/test_worker_startup.py` | 5 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B404` | `src/tools/audiocpp/install.py` | 14 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tools/audiocpp/install.py` | 45 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tools/audiocpp/install.py` | 51 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/audiocpp/install.py` | 51 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tools/audiocpp/install.py` | 94 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tools/audiocpp/install.py` | 107 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/audiocpp/install.py` | 107 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tools/audiocpp/install.py` | 116 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/audiocpp/install.py` | 116 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tools/audiocpp/write_catalog.py` | 11 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/tools/audiocpp/write_catalog.py` | 107 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/audiocpp/write_catalog.py` | 107 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tools/audiocpp/write_rankings.py` | 17 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/tools/audiocpp/write_rankings.py` | 30 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/audiocpp/write_rankings.py` | 30 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tools/build_desktop.py` | 14 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/tools/build_desktop.py` | 68 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/build_desktop.py` | 68 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tools/build_desktop.py` | 76 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tools/build_desktop.py` | 78 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/build_desktop.py` | 78 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tools/build_desktop.py` | 109 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/build_desktop.py` | 109 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/tools/build_desktop.py` | 110 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/tools/build_desktop.py` | 110 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/tools/build_desktop.py` | 158 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/tools/dev/check_decoder_mlx.py` | 36 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/tools/install_causal_conv1d_rocm_win.py` | 25 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tools/install_causal_conv1d_rocm_win.py` | 106 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/tools/package_cpp_backend.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/tools/package_cpp_backend.py` | 27 | CWE-78 |  | subprocess call - check for execution of untrusted input. |

_15 more findings in the JSON report._

### baidu/Unlimited-SVG

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| MEDIUM | bandit | `B615` | `infer_hf.py` | 28 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in snapshot_download() |
| MEDIUM | bandit | `B615` | `infer_hf.py` | 29 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B615` | `infer_hf.py` | 38 | CWE-494 |  | Unsafe Hugging Face Hub download without revision pinning in from_pretrained() |
| MEDIUM | bandit | `B314` | `infer_hf.py` | 70 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B314` | `infer_vllm.py` | 48 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| LOW | bandit | `B405` | `infer_hf.py` | 5 | CWE-20 |  | Using ElementTree to parse untrusted XML data is known to be vulnerable to XML attacks. Replace ElementTree with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. |
| LOW | bandit | `B405` | `infer_vllm.py` | 6 | CWE-20 |  | Using ElementTree to parse untrusted XML data is known to be vulnerable to XML attacks. Replace ElementTree with the equivalent defusedxml package, or make sure defusedxml.defuse_stdlib() is called. |

### gary23w/f-ck_data_brokers

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `src/fuck_data_brokers/commands.py` | 679 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 5 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 9 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | bandit | `B112` | `src/fuck_data_brokers/inbound.py` | 463 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B110` | `src/fuck_data_brokers/roster.py` | 138 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/fuck_data_brokers/vault.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/fuck_data_brokers/vault.py` | 27 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 63 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 77 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 102 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 118 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 125 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 139 | CWE-259 |  | Possible hardcoded password: 'test-token' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 148 | CWE-259 |  | Possible hardcoded password: 'temp-value' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 148 | CWE-259 |  | Possible hardcoded password: 'renew-value' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 169 | CWE-259 |  | Possible hardcoded password: '' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 170 | CWE-259 |  | Possible hardcoded password: 'new' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 170 | CWE-259 |  | Possible hardcoded password: 'short' |
| LOW | bandit | `B106` | `tests/test_form_problem.py` | 132 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_hardening.py` | 211 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_hardening.py` | 316 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_hardening.py` | 325 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_inbox.py` | 60 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_inbox.py` | 214 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B101` | `tests/test_inbox.py` | 410 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B106` | `tests/test_inbox.py` | 737 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B404` | `tests/test_launcher.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_launcher.py` | 23 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_mcp.py` | 80 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_password.py` | 15 | CWE-259 |  | Possible hardcoded password: 'correct horse battery staple' |
| LOW | bandit | `B105` | `tests/test_regional_batch.py` | 15 | CWE-259 |  | Possible hardcoded password: 'test-password' |
| LOW | bandit | `B106` | `tests/test_regional_coverage.py` | 217 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_regional_coverage.py` | 379 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B404` | `tests/test_repository.py` | 5 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `tests/test_repository.py` | 15 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `tests/test_repository.py` | 15 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_requests.py` | 375 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B404` | `tests/test_safekeeping.py` | 12 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_safekeeping.py` | 29 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B106` | `tests/test_simplelogin.py` | 49 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_simplelogin.py` | 52 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_simplelogin.py` | 75 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_simplelogin.py` | 80 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_warning.py` | 86 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_warning.py` | 122 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_warning.py` | 148 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_world_coverage.py` | 157 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |

### walidboulanouar/freefall

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `app/scripts/bench_pointer.py` | 52 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'run' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| MEDIUM | bandit | `B608` | `scripts/ci/check_msi.py` | 130 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B608` | `scripts/ci/check_msi.py` | 149 | CWE-89 |  | Possible SQL injection vector through string-based query construction. |
| MEDIUM | bandit | `B202` | `scripts/dmg_brain.py` | 392 | CWE-22 |  | Found tarfile.extractall(members=?) but couldn't identify the type of members. Check if the members were properly validated {'Other': 'members'}). |
| MEDIUM | bandit | `B108` | `tests/test_chatgpt_provider.py` | 838 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B103` | `tests/test_doctor_data_folder.py` | 72 | CWE-732 |  | Chmod setting a permissive mask 0o755 on file (shared). |
| MEDIUM | bandit | `B108` | `tests/test_open_links.py` | 76 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_provider_warm.py` | 63 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B314` | `tests/test_windows_msi_installer.py` | 36 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B108` | `tests/ws_test_server.py` | 21 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| LOW | bandit | `B404` | `app/scripts/bench_pointer.py` | 19 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `app/scripts/bench_pointer.py` | 52 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `clients/linux/fixtures/gtk_fixture.py` | 19 | CWE-259 |  | Possible hardcoded password: 'hunter2-not-for-the-model' |
| LOW | bandit | `B404` | `scripts/bench_speed.py` | 53 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B311` | `scripts/bench_speed.py` | 338 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `scripts/bench_speed.py` | 623 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B607` | `scripts/bench_speed.py` | 734 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/bench_speed.py` | 734 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/ci/check_msi.py` | 33 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/ci/check_msi.py` | 74 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/ci/check_msi.py` | 79 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/ci/gate.py` | 25 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `scripts/ci/gate.py` | 168 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/ci/gate.py` | 197 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/ci/gate.py` | 197 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `scripts/dmg_brain.py` | 34 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 106 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 106 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 280 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 280 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 375 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 375 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 394 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 429 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 463 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 613 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 670 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 676 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 678 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `scripts/dmg_brain.py` | 679 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/dmg_brain.py` | 679 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freefall/accounts.py` | 27 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/accounts.py` | 132 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freefall/act/ax.py` | 60 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/act/executor.py` | 167 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/act/focus.py` | 24 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/act/focus.py` | 62 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freefall/act/focus.py` | 110 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freefall/act/interrupt.py` | 109 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/act/interrupt_win.py` | 128 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/act/interrupt_win.py` | 139 | CWE-703 |  | Try, Except, Pass detected. |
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
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 1562 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B110` | `src/freefall/brain/loop.py` | 2298 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/cli.py` | 414 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/cli.py` | 417 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B112` | `src/freefall/live/agent.py` | 410 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 223 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 274 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 430 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/interactions.py` | 436 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/live/openai.py` | 239 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/point/dexter.py` | 128 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/point/dexter.py` | 294 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/point/dexter.py` | 331 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freefall/providers/chatgpt.py` | 43 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freefall/providers/chatgpt.py` | 318 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freefall/providers/chatgpt.py` | 501 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freefall/providers/chatgpt.py` | 518 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B311` | `src/freefall/providers/fake.py` | 40 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B105` | `src/freefall/providers/gemini_computer_use.py` | 122 | CWE-259 |  | Possible hardcoded password: 'delete' |
| LOW | bandit | `B110` | `src/freefall/providers/gemini_live.py` | 321 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/providers/gemini_live.py` | 387 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freefall/providers/gemini_live.py` | 492 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B105` | `src/freefall/server/__init__.py` | 52 | CWE-259 |  | Possible hardcoded password: 'FREEFALL_OWNER_TOKEN' |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 183 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 214 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 218 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 219 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 220 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 221 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 230 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/gate_replay_cases.py` | 160 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 50 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 56 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 69 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 71 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 72 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 87 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 89 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 95 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 105 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 108 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 111 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 116 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 117 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 118 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 119 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 120 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 121 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 126 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 127 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_accounts.py` | 128 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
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
| LOW | bandit | `B404` | `tests/test_acting_lock.py` | 7 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_acting_lock.py` | 42 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 50 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 65 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 73 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 91 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 117 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 119 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 129 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 132 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 133 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 153 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 162 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acting_lock.py` | 163 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 36 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 37 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 39 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 40 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 41 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 42 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 51 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 52 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 58 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 59 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 61 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 68 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 100 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 109 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 110 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 116 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 119 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 125 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 126 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 132 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 134 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 151 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 153 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 157 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 161 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 172 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 174 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 175 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 185 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 186 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 187 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 198 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 199 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 211 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 212 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 214 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 216 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 224 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 238 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 239 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 240 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 258 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 259 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 261 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 262 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 263 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 264 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 265 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 266 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 267 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 273 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 275 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 280 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 286 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 287 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 288 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 296 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 297 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 300 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 301 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 303 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 305 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 317 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 318 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 320 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 328 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 334 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 336 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `tests/test_app_notes.py` | 341 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_app_notes.py` | 355 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `tests/test_app_notes.py` | 371 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 372 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 374 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 375 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 391 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 392 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 393 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 401 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 402 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 410 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 411 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 412 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 413 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 420 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 421 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 422 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 423 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 441 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 444 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 468 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 469 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 470 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 506 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 521 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 532 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_notes.py` | 539 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 36 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 37 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 38 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 46 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 47 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 53 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 60 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 61 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 62 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |

_5353 more findings in the JSON report._

