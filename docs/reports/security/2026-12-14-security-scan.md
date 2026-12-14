# Trending Python Repos: Static Security Scan (2026-12-14)

Static analysis with Bandit 1.9.4 (all tests) and Semgrep 1.189.0 with p/owasp-top-ten. Results are hints for review, not confirmed vulnerabilities. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Total | High | Medium | Low | Top rules |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 73 | 0 | 21 | 52 | `B603` (25), `B404` (10), `B607` (10), `B310` (9), `github-actions-mutable-action-tag` (7) |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 4 | 0 | 4 | 0 | `github-actions-mutable-action-tag` (4) |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 7 | 0 | 5 | 2 | `B615` (3), `B314` (2), `B405` (2) |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 29 | 0 | 1 | 28 | `B105` (7), `B603` (5), `B311` (5), `B404` (4), `dependabot-missing-cooldown` (2) |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 6418 | 11 | 61 | 6346 | `B101` (6108), `B603` (93), `B404` (59), `B607` (34), `B310` (32) |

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
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `src/fuck_data_brokers/commands.py` | 359 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 5 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 9 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | bandit | `B404` | `src/fuck_data_brokers/browser.py` | 12 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/fuck_data_brokers/browser.py` | 122 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/fuck_data_brokers/browser.py` | 136 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B112` | `src/fuck_data_brokers/inbound.py` | 269 | CWE-703 |  | Try, Except, Continue detected. |
| LOW | bandit | `B311` | `src/fuck_data_brokers/persona.py` | 233 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B110` | `src/fuck_data_brokers/roster.py` | 62 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B105` | `tests/test_hardening.py` | 131 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_hardening.py` | 218 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B106` | `tests/test_hardening.py` | 227 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_inbox.py` | 60 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_inbox.py` | 179 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B101` | `tests/test_inbox.py` | 282 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `tests/test_launcher.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_launcher.py` | 23 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_mcp.py` | 80 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B105` | `tests/test_password.py` | 15 | CWE-259 |  | Possible hardcoded password: 'correct horse battery staple' |
| LOW | bandit | `B311` | `tests/test_persona.py` | 158 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `tests/test_persona.py` | 162 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `tests/test_persona.py` | 162 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `tests/test_persona.py` | 169 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B404` | `tests/test_repository.py` | 5 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `tests/test_repository.py` | 15 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `tests/test_repository.py` | 15 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/test_requests.py` | 373 | CWE-259 |  | Possible hardcoded password: 'app-password-for-test' |
| LOW | bandit | `B404` | `tests/test_safekeeping.py` | 11 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_safekeeping.py` | 28 | CWE-78 |  | subprocess call - check for execution of untrusted input. |

### microsoft/FreeHand

| Severity | Tool | Rule | File | Line | CWE | OWASP | Message |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| HIGH | semgrep | `run-shell-injection` | `.github/workflows/desktop-release.yml` | 101 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". |
| HIGH | bandit | `B602` | `src/freehand/hooks.py` | 83 | CWE-78 |  | subprocess call with shell=True identified, security issue. |
| HIGH | semgrep | `subprocess-shell-true` | `src/freehand/hooks.py` | 83 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Found 'subprocess' function 'run' with 'shell=True'. This is dangerous because this call will spawn the command using a shell process. Doing so propagates current shell settings and variables, which makes it much easier for a malicious actor to execute commands. Use 'shell=False' instead. |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `src/freehand/runtime/copilot.py` | 102 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'Popen' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| HIGH | bandit | `B324` | `src/freehand/runtime/wsclient.py` | 128 | CWE-327 |  | Use of weak SHA1 hash for security. Consider usedforsecurity=False |
| HIGH | semgrep | `dangerous-os-exec-tainted-env-args` | `src/freehand/terminal_child.py` | 13 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Found user controlled content when spawning a process. This is dangerous because it allows a malicious actor to execute commands. |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `src/freehand/terminals.py` | 36 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'Popen' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| HIGH | semgrep | `dangerous-subprocess-use-tainted-env-args` | `src/freehand/ui.py` | 2544 | CWE-78 | A01:2017 - Injection; A03:2021 - Injection; A05:2025 - Injection | Detected subprocess function 'call' with user controlled data. A malicious actor could leverage this to perform command injection. You may consider using 'shlex.quote()'. |
| HIGH | bandit | `B324` | `tests/fake_ws.py` | 76 | CWE-327 |  | Use of weak SHA1 hash for security. Consider usedforsecurity=False |
| HIGH | bandit | `B602` | `tests/test_packaging.py` | 121 | CWE-78 |  | subprocess call with shell=True identified, security issue. |
| HIGH | bandit | `B324` | `tests/test_stream_stall.py` | 136 | CWE-327 |  | Use of weak SHA1 hash for security. Consider usedforsecurity=False |
| MEDIUM | bandit | `B310` | `.github/scripts/pr_hygiene.py` | 88 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `scripts/model-icons.py` | 31 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `scripts/model-metadata.py` | 33 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `src/freehand/acp_mcp.py` | 241 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `src/freehand/cli.py` | 66 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `src/freehand/control.py` | 1079 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `src/freehand/daemon.py` | 64 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `src/freehand/integrations/harbor.py` | 113 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `src/freehand/integrations/harbor.py` | 113 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `src/freehand/mcp.py` | 170 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B104` | `src/freehand/runtime/agent.py` | 615 | CWE-605 |  | Possible binding to all interfaces. |
| MEDIUM | bandit | `B310` | `src/freehand/runtime/auth.py` | 117 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `src/freehand/runtime/auth.py` | 126 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | semgrep | `insecure-hash-algorithm-sha1` | `src/freehand/runtime/wsclient.py` | 128 | CWE-327 | A03:2017 - Sensitive Data Exposure; A02:2021 - Cryptographic Failures; A04:2025 - Cryptographic Failures | Detected SHA1 hash algorithm which is considered insecure. SHA1 is not collision resistant and is therefore not suitable as a cryptographic signature. Use SHA256 or SHA3 instead. |
| MEDIUM | bandit | `B108` | `src/freehand/server.py` | 126 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | semgrep | `react-unsanitized-method` | `src/freehand/web/welcome-motion.js` | 49 | CWE-79 | A07:2017 - Cross-Site Scripting (XSS); A03:2021 - Injection; A05:2025 - Injection | Detection of insertAdjacentHTML from non-constant definition. This can inadvertently expose users to cross-site scripting (XSS) attacks if this comes from user-provided input. If you have to use insertAdjacentHTML, consider using a sanitization library such as DOMPurify to sanitize your HTML. |
| MEDIUM | bandit | `B108` | `tests/test_acp.py` | 293 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_acp.py` | 296 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `tests/test_auth.py` | 37 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B314` | `tests/test_brand_assets.py` | 20 | CWE-20 |  | Using xml.etree.ElementTree.parse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.parse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B108` | `tests/test_hardening.py` | 29 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `tests/test_html_preview.py` | 21 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `tests/test_mcp.py` | 275 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_mcp.py` | 275 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_mcp_socket_paths.py` | 13 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_mcp_socket_paths.py` | 15 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_providers.py` | 303 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_providers.py` | 447 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 37 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 45 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 55 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 224 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 230 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 235 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 237 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 241 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 257 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 262 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 268 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 285 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 289 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 308 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 325 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 338 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 344 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 349 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_server.py` | 377 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `tests/test_tui_fixes.py` | 98 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_tui_fixes.py` | 364 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_tui_fixes.py` | 364 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_tui_fixes.py` | 366 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_tui_fixes.py` | 366 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B310` | `tests/test_web_e2e.py` | 105 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_web_e2e.py` | 230 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B310` | `tests/test_web_e2e.py` | 537 | CWE-22 |  | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. |
| MEDIUM | bandit | `B108` | `tests/test_web_files.py` | 49 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B108` | `tests/test_web_files.py` | 63 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| MEDIUM | bandit | `B314` | `tests/test_web_math.py` | 76 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B314` | `tests/test_web_math.py` | 89 | CWE-20 |  | Using xml.etree.ElementTree.fromstring to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.fromstring with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B314` | `tests/test_web_ui.py` | 436 | CWE-20 |  | Using xml.etree.ElementTree.parse to parse untrusted XML data is known to be vulnerable to XML attacks. Replace xml.etree.ElementTree.parse with its defusedxml equivalent function or make sure defusedxml.defuse_stdlib() is called |
| MEDIUM | bandit | `B108` | `tests/test_worktree_files.py` | 32 | CWE-377 |  | Probable insecure usage of temp file/directory. |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 3 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 7 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 11 | CWE-829 | A08:2021 - Software and Data Integrity Failures | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown |
| LOW | bandit | `B404` | `.github/scripts/ci.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `.github/scripts/ci.py` | 60 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `.github/scripts/ci.py` | 60 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `.github/scripts/ci.py` | 90 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `.github/scripts/npm_audit.py` | 10 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `.github/scripts/npm_audit.py` | 63 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `.github/scripts/npm_audit.py` | 63 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `scripts/model-icons.py` | 51 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `scripts/model-icons.py` | 55 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/freehand/acp_mcp.py` | 17 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/acp_mcp.py` | 189 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/cli.py` | 8 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B101` | `src/freehand/cli.py` | 470 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B603` | `src/freehand/cli.py` | 1030 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/cli.py` | 1143 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/cli.py` | 1143 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/cli.py` | 1191 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freehand/control.py` | 277 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freehand/daemon.py` | 14 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/daemon.py` | 111 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/hooks.py` | 18 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B404` | `src/freehand/inputs.py` | 7 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 58 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 58 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 93 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 219 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 219 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 223 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 223 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 230 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 230 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 232 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 232 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 234 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 234 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 237 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 237 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B607` | `src/freehand/inputs.py` | 260 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/inputs.py` | 260 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freehand/inputs.py` | 266 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freehand/integrations/harbor.py` | 80 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/freehand/limits.py` | 21 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/limits.py` | 72 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/limits.py` | 84 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freehand/limits.py` | 90 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freehand/limits.py` | 95 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `src/freehand/mcp.py` | 28 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/mcp.py` | 78 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `src/freehand/mcp.py` | 89 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freehand/mcp.py` | 106 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freehand/mcp.py` | 118 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B603` | `src/freehand/mcp.py` | 447 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B311` | `src/freehand/meter.py` | 136 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B311` | `src/freehand/meter.py` | 330 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B404` | `src/freehand/runtime/agent.py` | 37 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B105` | `src/freehand/runtime/agent.py` | 217 | CWE-259 |  | Possible hardcoded password: 'None' |
| LOW | bandit | `B105` | `src/freehand/runtime/agent.py` | 254 | CWE-259 |  | Possible hardcoded password: 'USD per token used for the cost shown to you: input, cached_input, output and optionally cache_write (default: the input rate); null = the built-in price of the model (a gateway prefix such as gw- is ignored), or no cost shown when the model is unknown' |
| LOW | bandit | `B311` | `src/freehand/runtime/agent.py` | 663 | CWE-330 |  | Standard pseudo-random generators are not suitable for security/cryptographic purposes. |
| LOW | bandit | `B110` | `src/freehand/runtime/agent.py` | 782 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freehand/runtime/agent.py` | 797 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freehand/runtime/agent.py` | 813 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freehand/runtime/agent.py` | 821 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B603` | `src/freehand/runtime/agent.py` | 1530 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freehand/runtime/agent.py` | 1565 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B110` | `src/freehand/runtime/agent.py` | 1902 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B105` | `src/freehand/runtime/auth.py` | 427 | CWE-259 |  | Possible hardcoded password: 'refresh_token' |
| LOW | bandit | `B404` | `src/freehand/runtime/copilot.py` | 10 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/runtime/copilot.py` | 102 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freehand/runtime/providers.py` | 1582 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freehand/server.py` | 28 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B606` | `src/freehand/server.py` | 224 | CWE-78 |  | Starting a process without a shell. |
| LOW | bandit | `B603` | `src/freehand/server.py` | 227 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/server.py` | 695 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/session.py` | 13 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/session.py` | 940 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/snapshots.py` | 20 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/snapshots.py` | 158 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/snapshots.py` | 202 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/snapshots.py` | 215 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/snapshots.py` | 365 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/snapshots.py` | 388 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B606` | `src/freehand/terminal_child.py` | 13 | CWE-78 |  | Starting a process without a shell. |
| LOW | bandit | `B404` | `src/freehand/terminals.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/terminals.py` | 36 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/tui.py` | 566 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/tui.py` | 570 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/tui.py` | 841 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/tui.py` | 855 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B404` | `src/freehand/ui.py` | 18 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B110` | `src/freehand/ui.py` | 1649 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B101` | `src/freehand/ui.py` | 1705 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `src/freehand/ui.py` | 1950 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B607` | `src/freehand/ui.py` | 1978 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `src/freehand/ui.py` | 1978 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B603` | `src/freehand/ui.py` | 2544 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B110` | `src/freehand/ui.py` | 3148 | CWE-703 |  | Try, Except, Pass detected. |
| LOW | bandit | `B404` | `src/freehand/workbench.py` | 11 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `src/freehand/workbench.py` | 79 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/acp_sdk_smoke.py` | 50 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/acp_sdk_smoke.py` | 54 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/acp_sdk_smoke.py` | 58 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/acp_sdk_smoke.py` | 59 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/acp_sdk_smoke.py` | 66 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/browser_ui.py` | 33 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `tests/fakes.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B607` | `tests/fakes.py` | 140 | CWE-78 |  | Starting a process with a partial executable path |
| LOW | bandit | `B603` | `tests/fakes.py` | 140 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B105` | `tests/fakes.py` | 226 | CWE-259 |  | Possible hardcoded password: 'Bearer' |
| LOW | bandit | `B105` | `tests/fakes.py` | 242 | CWE-259 |  | Possible hardcoded password: 'refresh-0' |
| LOW | bandit | `B404` | `tests/pty_driver.py` | 9 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/pty_driver.py` | 22 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/repl_driver.py` | 62 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B404` | `tests/test_acp.py` | 7 | CWE-78 |  | Consider possible security implications associated with the subprocess module. |
| LOW | bandit | `B603` | `tests/test_acp.py` | 23 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 52 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 53 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 63 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 85 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 86 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 116 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 118 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 119 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 120 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 121 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 123 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 125 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 126 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 137 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 138 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 139 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 142 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 143 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 148 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 149 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 150 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 151 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 172 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 174 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 177 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 178 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 198 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 200 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 202 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 203 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 205 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 206 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 207 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B603` | `tests/test_acp.py` | 210 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 212 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 230 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 231 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 236 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 255 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 259 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 260 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 277 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 280 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 281 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 292 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 295 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 297 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 298 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 324 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 327 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 329 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 345 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 375 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 380 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 381 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 382 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 392 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 393 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 398 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 399 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 402 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 421 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 423 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 425 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B603` | `tests/test_acp.py` | 434 | CWE-78 |  | subprocess call - check for execution of untrusted input. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 443 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 444 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 463 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 483 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 484 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 485 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 487 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 488 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 506 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 526 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp.py` | 527 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 30 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 83 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 84 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 85 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 86 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 87 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 89 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 90 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 91 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 95 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 96 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 100 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 108 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 112 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 130 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 149 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 152 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 154 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 178 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 232 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_acp_mcp.py` | 259 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 61 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 64 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 65 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 82 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 83 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 85 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 86 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 87 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 105 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 106 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 107 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 117 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 135 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |
| LOW | bandit | `B101` | `tests/test_anthropic_images.py` | 136 | CWE-703 |  | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. |

_6118 more findings in the JSON report._

