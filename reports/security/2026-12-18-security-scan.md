# Trending Python Repos: Static Security Scan (2026-12-18)

Static analysis with Bandit 1.9.4 (all tests) and Semgrep 1.189.0 with p/owasp-top-ten. Results are hints for review, not confirmed vulnerabilities. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Total | High | Medium | Low | Top rules |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 73 | 0 | 21 | 52 | `B603` (25), `B404` (10), `B607` (10), `B310` (9), `github-actions-mutable-action-tag` (7) |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 4 | 0 | 4 | 0 | `github-actions-mutable-action-tag` (4) |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 7 | 0 | 5 | 2 | `B615` (3), `B314` (2), `B405` (2) |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 42 | 0 | 1 | 41 | `B105` (20), `B106` (7), `B404` (4), `B603` (4), `dependabot-missing-cooldown` (2) |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 5226 | 1 | 9 | 5216 | `B101` (5074), `B603` (55), `B404` (27), `B607` (24), `B110` (17) |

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

### RitOnchain/awesome-claude-trading

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 18 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 19 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 34 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |
| MEDIUM | semgrep | `github-actions-mutable-action-tag` | `.github/workflows/checks.yml` | 36 | CWE-1357 | A08:2021 - Software and Data Integrity Failures; A08:2025 - Software and Data Integrity Failures | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. |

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
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `src/fuck_data_brokers/commands.py` | 465 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 5 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 9 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | bandit | `B112` | `src/fuck_data_brokers/inbound.py` | 417 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B110` | `src/fuck_data_brokers/roster.py` | 98 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/fuck_data_brokers/vault.py` | 6 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/fuck_data_brokers/vault.py` | 27 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 63 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 77 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 98 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 104 | CWE-259 |  | Possible hardcoded password: 'fake' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 118 | CWE-259 |  | Possible hardcoded password: 'test-token' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 127 | CWE-259 |  | Possible hardcoded password: 'temp-value' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 127 | CWE-259 |  | Possible hardcoded password: 'renew-value' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 148 | CWE-259 |  | Possible hardcoded password: '' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 149 | CWE-259 |  | Possible hardcoded password: 'new' |
| LOW | bandit | `B105` | `tests/test_cloudmail.py` | 149 | CWE-259 |  | Possible hardcoded password: 'short' |
| LOW | bandit | `B106` | `tests/test_form_problem.py` | 132 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_hardening.py` | 192 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_hardening.py` | 279 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_hardening.py` | 288 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_inbox.py` | 60 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_inbox.py` | 179 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B101` | `tests/test_inbox.py` | 375 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B106` | `tests/test_inbox.py` | 653 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B404` | `tests/test_launcher.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_launcher.py` | 23 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_mcp.py` | 80 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_password.py` | 15 | CWE-259 |  | Possible hardcoded password: 'correct horse battery staple' |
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
| LOW | bandit | `B404` | `scripts/ci/gate.py` | 19 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `scripts/ci/gate.py` | 66 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `scripts/ci/gate.py` | 66 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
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
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 98 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 98 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 99 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 99 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 237 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 237 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 239 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 239 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freefall/bench_live.py` | 696 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freefall/bench_live.py` | 696 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freefall/brain/loop.py` | 1304 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B110` | `src/freefall/brain/loop.py` | 1977 | CWE-703 |  | Try, Except, Pass detected. |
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
| LOW | bandit | `B105` | `src/freefall/server/__init__.py` | 50 | CWE-259 |  | Possible hardcoded password: 'FREEFALL_OWNER_TOKEN' |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 166 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 172 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 173 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 174 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 175 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/bench/everyday_requests/test_everyday_requests.py` | 184 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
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
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 64 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 70 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_app_provider.py` | 81 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |

_4926 more findings in the JSON report._

