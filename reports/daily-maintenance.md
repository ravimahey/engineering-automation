# Engineering Daily Maintenance Report

> **Generated at**: `2026-12-21 11:28:11 UTC`  
> **Execution Status**: 🔴 FAILED  
> **Trigger Event**: `schedule`  
> **Commit Reference**: `4711fc8852ba0b64a654bbf4a25323ce2614276e`

## Executive Summary

| Category | Status | Details |
| :--- | :--- | :--- |
| **Overall Health** | 🔴 FAILED | Systematic daily verification complete |
| **Repository Structure** | PASSED | Required files, directories & clean tree |
| **YAML & Workflows** | PASSED | Syntactic compliance, permissions & action pinning |
| **Automated Tests** | FAILED | 14/15 tests passed in 3.17s |
| **Secret Scanning** | FAILED | 247 files audited |
| **Dependency Health** | WARNING | 2 update(s) available |

## Automated Activities Performed

1. **Repository Structural Audit**: Validated directory hierarchy (`.github/workflows`, `scripts`, `reports`, `tests`), core files, and checked for prohibited temporary or cache files.
2. **Configuration & Workflow Linting**: Verified YAML syntax integrity across repository configs; verified GitHub Actions permission scopes, SHA action pinning, and execution timeout bounds.
3. **Security & Secret Scanning**: Audited code and markdown against credential patterns (AWS, GitHub PATs, private keys, generic tokens); inspected `.gitignore` rules.
4. **Dependency Health Check**: Checked `requirements.txt` specifications and queried PyPI for upstream releases.
5. **Unit Test Execution**: Ran regression test suite and generated structured execution metrics.
6. **Report Compilation & Audit Trail**: Updated persistent maintenance log and synchronized repository health state.

## Dependency Health Matrix

| Package | Current Spec | Latest Version | Update Available | Status |
| :--- | :--- | :--- | :---: | :--- |
| `PyYAML` | `6.0.2` | `6.0.5` | Yes | `UPDATE_AVAILABLE` |
| `pytest` | `8.3.4` | `9.2.0` | Yes | `UPDATE_AVAILABLE` |

## Issues & Findings

- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `README.md:366`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:398`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:399`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:400`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:402`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:403`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:405`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:408`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:413`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:416`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:417`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:418`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:419`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:420`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:421`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:422`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:440`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.md:511`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:129`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:130`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:131`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:132`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:133`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.md:146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:127`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:128`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:129`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:130`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:131`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:132`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:134`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:142`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:145`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:147`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:148`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:470`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.md:534`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1281`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1293`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1305`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1317`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1329`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1341`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1365`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1461`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1497`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1509`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1521`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1533`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:1708`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:2560`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.json:35212`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1218`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1230`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1242`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1254`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1266`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1278`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1302`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1338`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1398`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1434`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1446`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1458`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:1470`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:81020`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:81788`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-16-security-scan.json:109424`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1293`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1305`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1317`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1329`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1341`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1353`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1377`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1413`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1473`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1509`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1521`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1533`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1545`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1557`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1569`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1581`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:1756`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:2608`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.json:35608`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4453`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4465`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4477`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4489`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4501`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4513`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4537`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4573`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4633`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4669`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4681`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4693`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4705`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4717`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4729`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4741`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:4916`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:5768`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.json:38768`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:138`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:139`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:140`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:141`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:142`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:144`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:147`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:152`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:155`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:156`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:157`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:158`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:159`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:160`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:161`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:179`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-18-security-scan.md:250`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:402`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:403`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:404`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:405`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:406`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:408`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:411`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:416`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:419`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:420`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:421`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:422`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:423`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:424`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:425`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:443`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-20-security-scan.md:514`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1197`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1209`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1221`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1233`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1245`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1293`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-14-security-scan.json:1401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4417`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4429`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4441`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4453`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4465`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4477`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4501`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4537`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4597`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4633`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4645`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4657`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4669`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4681`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4693`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4705`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:4880`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:5732`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-19-security-scan.json:38732`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:136`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:138`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:139`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:140`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:141`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:143`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:151`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:154`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:155`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:156`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:157`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:175`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/2026-12-17-security-scan.md:246`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/walidboulanouar_freefall.bandit.json:4582`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/walidboulanouar_freefall.bandit.json:6205`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/walidboulanouar_freefall.bandit.json:61525`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1097`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1107`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1127`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1147`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1157`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1167`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1187`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1207`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1247`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1307`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1407`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1458`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1468`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1478`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1488`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1498`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1508`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1518`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1528`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1548`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1568`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-18/gary23w_f-ck_data_brokers.bandit.json:1588`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:818`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:838`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:848`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:858`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:878`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:898`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:978`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-14/gary23w_f-ck_data_brokers.bandit.json:1158`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/walidboulanouar_freefall.bandit.json:4504`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/walidboulanouar_freefall.bandit.json:6127`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/walidboulanouar_freefall.bandit.json:60865`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1064`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1074`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1094`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1114`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1124`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1134`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1154`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1174`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1214`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1274`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1374`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1425`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1435`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1445`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1455`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1465`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1475`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1485`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-17/gary23w_f-ck_data_brokers.bandit.json:1495`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/walidboulanouar_freefall.bandit.json:4582`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/walidboulanouar_freefall.bandit.json:6205`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/walidboulanouar_freefall.bandit.json:61525`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1110`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1120`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1140`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1160`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1170`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1180`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1200`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1220`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1260`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1320`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1420`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1471`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1481`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1491`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1501`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1511`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1521`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1531`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1541`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1561`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1581`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-19/gary23w_f-ck_data_brokers.bandit.json:1601`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/walidboulanouar_freefall.bandit.json:4582`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/walidboulanouar_freefall.bandit.json:6205`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/walidboulanouar_freefall.bandit.json:61525`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1136`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1166`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1186`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1196`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1206`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1226`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1246`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1286`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1346`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1446`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1497`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1507`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1517`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1527`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1537`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1547`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1557`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1567`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1587`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1607`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-20/gary23w_f-ck_data_brokers.bandit.json:1627`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/walidboulanouar_freefall.bandit.json:3880`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/walidboulanouar_freefall.bandit.json:5319`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/walidboulanouar_freefall.bandit.json:51607`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1064`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1074`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1094`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1114`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1124`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1134`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1154`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1174`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1214`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1274`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1374`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1425`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1435`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1445`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1455`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1465`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1475`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1485`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `reports/security/security-raw/2026-12-16/gary23w_f-ck_data_brokers.bandit.json:1495`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:398`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:399`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:400`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:402`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:403`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:405`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:408`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:413`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:416`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:417`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:418`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:419`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:420`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:421`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:422`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:440`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.md:511`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:129`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:130`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:131`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:132`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:133`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.md:146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:127`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:128`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:129`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:130`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:131`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:132`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:134`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:142`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:145`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:147`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:148`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:470`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.md:534`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1281`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1293`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1305`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1317`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1329`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1341`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1365`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1461`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1497`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1509`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1521`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1533`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:1708`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:2560`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.json:35212`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1218`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1230`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1242`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1254`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1266`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1278`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1302`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1338`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1398`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1434`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1446`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1458`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:1470`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:81020`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:81788`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-16-security-scan.json:109424`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1293`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1305`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1317`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1329`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1341`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1353`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1377`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1413`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1473`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1509`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1521`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1533`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1545`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1557`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1569`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1581`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:1756`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:2608`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.json:35608`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4453`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4465`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4477`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4489`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4501`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4513`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4537`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4573`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4633`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4669`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4681`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4693`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4705`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4717`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4729`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4741`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:4916`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:5768`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.json:38768`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:138`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:139`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:140`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:141`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:142`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:144`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:147`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:152`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:155`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:156`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:157`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:158`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:159`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:160`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:161`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:179`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-18-security-scan.md:250`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:402`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:403`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:404`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:405`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:406`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:408`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:411`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:416`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:419`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:420`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:421`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:422`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:423`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:424`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:425`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:443`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-20-security-scan.md:514`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1197`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1209`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1221`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1233`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1245`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1293`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-14-security-scan.json:1401`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4417`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4429`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4441`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4453`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4465`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4477`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4501`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4537`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4597`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4633`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4645`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4657`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4669`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4681`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4693`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4705`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:4880`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:5732`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-19-security-scan.json:38732`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:136`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:137`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:138`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:139`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:140`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:141`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:143`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:146`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:151`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:154`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:155`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:156`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:157`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:175`
- ⚠️ Security: Detected potential secret (Generic API Secret Assignment) in `docs/reports/security/2026-12-17-security-scan.md:246`
- ⚠️ Testing: 1 failures and 0 errors detected during test run.
- ⚠️ Dependencies: Update available for `PyYAML` (Current: `6.0.2`, Latest: `6.0.5`)
- ⚠️ Dependencies: Update available for `pytest` (Current: `8.3.4`, Latest: `9.2.0`)

## Recommended Actions

1. URGENT: Immediately revoke exposed credentials and sanitize git commit history.
1. Inspect failed unit tests in CI log and fix regressions in scripts.
1. Evaluate outdated Python packages and schedule version bumps in `requirements.txt`.

## Execution History Log

| Date | UTC Timestamp | Status | Trigger | Commit | Summary |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-21 | 2026-12-21 11:28:11 UTC | FAILED | schedule | 4711fc88 | 14/15 tests passed, 505 findings |
| 2026-12-20 | 2026-12-20 09:52:51 UTC | FAILED | schedule | d47985dd | 14/15 tests passed, 406 findings |
| 2026-12-19 | 2026-12-19 09:49:59 UTC | FAILED | schedule | dc9c3354 | 14/15 tests passed, 307 findings |
| 2026-12-18 | 2026-12-18 10:16:31 UTC | FAILED | schedule | 7f15d051 | 14/15 tests passed, 208 findings |
| 2026-12-17 | 2026-12-17 10:44:43 UTC | FAILED | schedule | c706c202 | 14/15 tests passed, 124 findings |
| 2026-12-16 | 2026-12-16 15:00:41 UTC | FAILED | schedule | d9d7ff1b | 14/15 tests passed, 114 findings |
| 2026-12-15 | 2026-12-15 23:59:14 UTC | FAILED | schedule | 20307ae9 | 14/15 tests passed, 40 findings |
| 2026-12-14 | 2026-12-14 20:21:05 UTC | FAILED | schedule | 47b149e5 | 14/15 tests passed, 40 findings |
| 2026-12-13 | 2026-12-13 18:46:47 UTC | WARNING | schedule | 8732cada | 15/15 tests passed, 2 findings |
| 2026-12-12 | 2026-12-12 19:12:48 UTC | WARNING | schedule | c70b2cda | 15/15 tests passed, 2 findings |
| 2026-12-11 | 2026-12-11 20:24:19 UTC | WARNING | schedule | 8df6442c | 15/15 tests passed, 2 findings |
| 2026-12-10 | 2026-12-10 19:10:26 UTC | WARNING | schedule | 2b99d1b3 | 15/15 tests passed, 2 findings |
| 2026-12-09 | 2026-12-09 17:35:23 UTC | WARNING | schedule | 2a09d4b8 | 15/15 tests passed, 2 findings |
| 2026-12-08 | 2026-12-08 15:07:36 UTC | WARNING | schedule | 577d792b | 15/15 tests passed, 2 findings |
| 2026-12-07 | 2026-12-07 14:35:11 UTC | WARNING | schedule | 0f55da95 | 15/15 tests passed, 2 findings |
| 2026-12-06 | 2026-12-06 12:50:04 UTC | WARNING | schedule | 73d231f3 | 15/15 tests passed, 2 findings |
| 2026-12-05 | 2026-12-05 12:52:07 UTC | WARNING | schedule | 28db25f0 | 15/15 tests passed, 2 findings |
| 2026-12-04 | 2026-12-04 04:56:21 UTC | WARNING | schedule | 991f58bf | 15/15 tests passed, 2 findings |
| 2026-12-03 | 2026-12-03 03:23:36 UTC | WARNING | schedule | 1c950d4e | 15/15 tests passed, 2 findings |
| 2026-12-01 | 2026-12-01 22:10:34 UTC | WARNING | schedule | baa2fdc3 | 15/15 tests passed, 2 findings |
