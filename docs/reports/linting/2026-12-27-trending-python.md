# Trending Python Repos: Lint Report (2026-12-27)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [21ar/open-ui](https://github.com/21ar/open-ui) | 15 | `I001` (7), `F401` (2), `C408` (2) | 4 |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 558 | `UP031` (367), `RUF059` (34), `RUF100` (29) | 35 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
| [codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron) | 8720 | `UP006` (3597), `UP045` (1835), `UP035` (954) | 863 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 2044 | `C408` (606), `RUF059` (435), `I001` (215) | 360 |

## Details

### 21ar/open-ui

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `build.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `build.py` | 1 | `F401` | `glob` imported but unused |
| `build.py` | 4 | `SIM115` | Use a context manager for opening files |
| `build.py` | 25 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `build.py` | 27 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `build.py` | 28 | `I001` | Import block is un-sorted or un-formatted |
| `build.py` | 199 | `I001` | Import block is un-sorted or un-formatted |
| `build.py` | 201 | `I001` | Import block is un-sorted or un-formatted |
| `guides.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `guides.py` | 50 | `FURB167` | Use of regular expression alias `re.I` |
| `guides.py` | 85 | `C414` | Unnecessary `sorted()` call within `set()` |
| `sample.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `sample.py` | 20 | `UP031` | Use format specifiers instead of percent format |
| `serve.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `serve.py` | 4 | `F401` | `os` imported but unused |

### 51bodila/all-uncensored-ai

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `make_charts.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `make_charts.py` | 35 | `I001` | Import block is un-sorted or un-formatted |
| `make_charts.py` | 35 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `make_charts.py` | 36 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `make_charts.py` | 37 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `make_charts.py` | 38 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `make_charts.py` | 70 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 157 | `RUF046` | Value being cast to `int` is already an integer |
| `make_charts.py` | 158 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 159 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 163 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 171 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 185 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 186 | `RUF046` | Value being cast to `int` is already an integer |
| `make_charts.py` | 188 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 189 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 199 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 201 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 209 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 216 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 217 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 251 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 258 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 274 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 286 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 292 | `UP031` | Use format specifiers instead of percent format |
| `make_charts.py` | 301 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 77 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 79 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 102 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 117 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 132 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 196 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 198 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `update_models.py` | 198 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 207 | `BLE001` | Do not catch blind exception: `Exception` |
| `update_models.py` | 208 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 214 | `BLE001` | Do not catch blind exception: `Exception` |
| `update_models.py` | 215 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 269 | `FURB122` | Use of `f.write` in a for loop |
| `update_models.py` | 270 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 293 | `FURB167` | Use of regular expression alias `re.I` |
| `update_models.py` | 309 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 316 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 321 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 354 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 369 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 376 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 405 | `FURB167` | Use of regular expression alias `re.I` |
| `update_models.py` | 427 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 432 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 439 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 498 | `FURB167` | Use of regular expression alias `re.I` |
| `update_models.py` | 525 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 536 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 542 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 543 | `UP032` | Use f-string instead of `format` call |
| `update_models.py` | 554 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 588 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 619 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 646 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 699 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 722 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 739 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 785 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 809 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 814 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 839 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 846 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 848 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 856 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 861 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 877 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 879 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 881 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 882 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 884 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 886 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 888 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 890 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 892 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 910 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 939 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 945 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 964 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 965 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 966 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 974 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 979 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 984 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 986 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 988 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 997 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 1009 | `UP017` | Use `datetime.UTC` alias |
| `update_models.py` | 1010 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 1027 | `UP031` | Use format specifiers instead of percent format |
| `update_models.py` | 1030 | `UP031` | Use format specifiers instead of percent format |
| `test_cli.py` | 17 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_cli.py` | 37 | `UP022` | Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE` |
| `test_cli.py` | 37 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_cli.py` | 39 | `UP021` | `universal_newlines` is deprecated, use `text` |
| `test_cli.py` | 46 | `UP031` | Use format specifiers instead of percent format |
| `test_cli.py` | 63 | `RUF059` | Unpacked variable `code` is never used |
| `test_cli.py` | 79 | `RUF059` | Unpacked variable `code` is never used |
| `test_cli.py` | 100 | `RUF059` | Unpacked variable `code` is never used |
| `test_cli.py` | 196 | `RUF059` | Unpacked variable `calls` is never used |
| `test_cli.py` | 214 | `RUF059` | Unpacked variable `calls` is never used |
| `test_cli.py` | 215 | `RUF059` | Unpacked variable `code` is never used |
| `test_cli.py` | 256 | `RUF012` | Mutable default value for class attribute |
| `test_detect.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `test_detect.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_detect.py` | 14 | `RUF012` | Mutable default value for class attribute |
| `test_detect.py` | 242 | `RUF012` | Mutable default value for class attribute |
| `test_detect.py` | 275 | `UP031` | Use format specifiers instead of percent format |
| `test_features_code_remove.py` | 7 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_code_remove.py` | 9 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_code_remove.py` | 38 | `UP031` | Use format specifiers instead of percent format |
| `test_features_code_remove.py` | 96 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 102 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 116 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_code_remove.py` | 120 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_code_remove.py` | 125 | `RUF012` | Mutable default value for class attribute |
| `test_features_code_remove.py` | 158 | `RUF059` | Unpacked variable `out` is never used |
| `test_features_code_remove.py` | 172 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 187 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 196 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_common.py` | 17 | `UP035` | `typing.Dict` is deprecated, use `dict` instead |
| `test_features_common.py` | 24 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_common.py` | 80 | `UP045` | Use `X \| None` for type annotations |
| `test_features_common.py` | 81 | `UP045` | Use `X \| None` for type annotations |
| `test_features_common.py` | 82 | `UP045` | Use `X \| None` for type annotations |
| `test_features_common.py` | 85 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `test_features_common.py` | 142 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_common.py` | 143 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_common.py` | 148 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `test_features_common.py` | 201 | `UP031` | Use format specifiers instead of percent format |
| `test_features_compare.py` | 8 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_compare.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_compare.py` | 101 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_compare.py` | 129 | `RUF059` | Unpacked variable `err` is never used |
| `test_features_compare.py` | 139 | `I001` | Import block is un-sorted or un-formatted |
| `test_features_modelfile.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `test_features_modelfile.py` | 8 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_modelfile.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_modelfile.py` | 19 | `UP031` | Use format specifiers instead of percent format |
| `test_features_ollama.py` | 17 | `RUF012` | Mutable default value for class attribute |
| `test_features_ollama.py` | 124 | `UP031` | Use format specifiers instead of percent format |
| `test_features_ollama.py` | 243 | `RUF059` | Unpacked variable `m` is never used |
| `test_features_ollama.py` | 308 | `RUF059` | Unpacked variable `call` is never used |
| `test_features_phone.py` | 7 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_phone.py` | 9 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_phone.py` | 143 | `RUF012` | Mutable default value for class attribute |
| `test_features_phone.py` | 168 | `RUF015` | Prefer `next(...)` over single element slice |
| `test_features_refusal.py` | 8 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_refusal.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_refusal.py` | 102 | `RUF059` | Unpacked variable `err` is never used |
| `test_features_update.py` | 9 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_update.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_features_update.py` | 46 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_update.py` | 46 | `RUF059` | Unpacked variable `items` is never used |
| `test_features_update.py` | 126 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_update.py` | 139 | `RUF059` | Unpacked variable `out` is never used |
| `test_features_update_models.py` | 6 | `F401` | `os` imported but unused |
| `test_features_update_models.py` | 28 | `UP031` | Use format specifiers instead of percent format |
| `test_features_update_models.py` | 111 | `RUF059` | Unpacked variable `dropped` is never used |
| `test_features_update_models.py` | 111 | `RUF059` | Unpacked variable `refreshed` is never used |
| `test_features_update_models.py` | 133 | `RUF059` | Unpacked variable `added` is never used |
| `test_features_update_models.py` | 133 | `RUF059` | Unpacked variable `dropped` is never used |
| `test_features_update_models.py` | 149 | `RUF059` | Unpacked variable `added` is never used |
| `test_features_update_models.py` | 245 | `RUF059` | Unpacked variable `dropped` is never used |
| `test_features_update_models.py` | 245 | `RUF059` | Unpacked variable `refreshed` is never used |
| `test_fit.py` | 9 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_fit.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_fit.py` | 24 | `UP031` | Use format specifiers instead of percent format |
| `test_grokbot.py` | 13 | `F401` | `uai.ollama` imported but unused |
| `test_grokbot.py` | 20 | `UP031` | Use format specifiers instead of percent format |
| `test_grokbot.py` | 80 | `RUF059` | Unpacked variable `body` is never used |
| `test_grokbot.py` | 139 | `UP031` | Use format specifiers instead of percent format |
| `test_kv.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_kv.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_models.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_models.py` | 15 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_models.py` | 25 | `RUF012` | Mutable default value for class attribute |
| `test_models.py` | 195 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_models.py` | 251 | `RUF059` | Unpacked variable `ms` is never used |
| `test_models.py` | 258 | `RUF059` | Unpacked variable `src` is never used |
| `test_models.py` | 444 | `I001` | Import block is un-sorted or un-formatted |
| `test_models.py` | 456 | `I001` | Import block is un-sorted or un-formatted |
| `test_models.py` | 468 | `I001` | Import block is un-sorted or un-formatted |
| `uai.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `uai.py` | 10 | `UP036` | Version block is outdated for minimum Python version |
| `uai.py` | 11 | `UP031` | Use format specifiers instead of percent format |
| `uai.py` | 16 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `chat.py` | 23 | `UP031` | Use format specifiers instead of percent format |
| `chat.py` | 29 | `UP031` | Use format specifiers instead of percent format |
| `chat.py` | 31 | `UP031` | Use format specifiers instead of percent format |
| `chat.py` | 38 | `UP031` | Use format specifiers instead of percent format |
| `cli.py` | 86 | `UP031` | Use format specifiers instead of percent format |
| `cli.py` | 156 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 192 | `UP031` | Use format specifiers instead of percent format |

_358 more issues not shown in Markdown; see the JSON report._

### RitOnchain/awesome-claude-trading

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `betting_against_beta.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `betting_against_beta.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `betting_against_beta.py` | 11 | `F401` | `pandas` imported but unused |
| `crypto_trend.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `crypto_trend.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `dual_momentum.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `dual_momentum.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `gtaa_trend_filter.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `gtaa_trend_filter.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `low_volatility.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `low_volatility.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `momentum_cross_sectional.py` | 11 | `I001` | Import block is un-sorted or un-formatted |
| `momentum_cross_sectional.py` | 12 | `I001` | Import block is un-sorted or un-formatted |
| `overnight_vs_intraday.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `overnight_vs_intraday.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `pairs_trading.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `pairs_trading.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `risk_parity.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `risk_parity.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `short_term_reversal.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `short_term_reversal.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `short_term_reversal.py` | 10 | `F401` | `pandas` imported but unused |
| `time_series_momentum.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `time_series_momentum.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `turn_of_month.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `turn_of_month.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `volatility_targeting.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `volatility_targeting.py` | 10 | `I001` | Import block is un-sorted or un-formatted |

### codeWithNitish01/OpenUltron

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `browser_assistant.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `browser_assistant.py` | 85 | `BLE001` | Do not catch blind exception: `Exception` |
| `browser_assistant.py` | 103 | `BLE001` | Do not catch blind exception: `Exception` |
| `debugger.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `debugger.py` | 100 | `BLE001` | Do not catch blind exception: `Exception` |
| `debugger.py` | 113 | `BLE001` | Do not catch blind exception: `Exception` |
| `reviewer.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `reviewer.py` | 89 | `BLE001` | Do not catch blind exception: `Exception` |
| `reviewer.py` | 102 | `BLE001` | Do not catch blind exception: `Exception` |
| `test_gen.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `test_gen.py` | 113 | `BLE001` | Do not catch blind exception: `Exception` |
| `test_gen.py` | 126 | `BLE001` | Do not catch blind exception: `Exception` |
| `daily_digest.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `daily_digest.py` | 56 | `UP017` | Use `datetime.UTC` alias |
| `daily_digest.py` | 88 | `BLE001` | Do not catch blind exception: `Exception` |
| `daily_digest.py` | 103 | `BLE001` | Do not catch blind exception: `Exception` |
| `research.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `research.py` | 80 | `BLE001` | Do not catch blind exception: `Exception` |
| `research.py` | 103 | `BLE001` | Do not catch blind exception: `Exception` |
| `doc_qa.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `doc_qa.py` | 75 | `BLE001` | Do not catch blind exception: `Exception` |
| `doc_qa.py` | 91 | `BLE001` | Do not catch blind exception: `Exception` |
| `doc_qa.py` | 103 | `BLE001` | Do not catch blind exception: `Exception` |
| `smart_inbox.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `smart_inbox.py` | 112 | `BLE001` | Do not catch blind exception: `Exception` |
| `smart_inbox.py` | 162 | `BLE001` | Do not catch blind exception: `Exception` |
| `multi_model_router.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `multi_model_router.py` | 80 | `BLE001` | Do not catch blind exception: `Exception` |
| `multi_model_router.py` | 97 | `BLE001` | Do not catch blind exception: `Exception` |
| `multi_model_router.py` | 141 | `BLE001` | Do not catch blind exception: `Exception` |
| `code_review.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `code_review.py` | 47 | `UP017` | Use `datetime.UTC` alias |
| `daily_digest.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `daily_digest.py` | 45 | `UP017` | Use `datetime.UTC` alias |
| `gym_scheduler.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `gym_scheduler.py` | 60 | `UP017` | Use `datetime.UTC` alias |
| `security_scanner.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `security_scanner.py` | 89 | `BLE001` | Do not catch blind exception: `Exception` |
| `security_scanner.py` | 107 | `BLE001` | Do not catch blind exception: `Exception` |
| `slack_preview.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `test_grounding.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `test_real_world.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `test_real_world.py` | 215 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `twitter_bot.py` | 301 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 347 | `UP017` | Use `datetime.UTC` alias |
| `twitter_bot.py` | 356 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 405 | `UP045` | Use `X \| None` for type annotations |
| `twitter_bot.py` | 420 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 506 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 533 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 606 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 615 | `RUF100` | Unused `noqa` directive (non-enabled: `ANN001`) |
| `twitter_bot.py` | 646 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 670 | `UP045` | Use `X \| None` for type annotations |
| `twitter_bot.py` | 676 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 703 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 710 | `UP045` | Use `X \| None` for type annotations |
| `twitter_bot.py` | 761 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 802 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 870 | `RUF100` | Unused `noqa` directive (non-enabled: `ANN001`) |
| `twitter_bot.py` | 903 | `RUF100` | Unused `noqa` directive (non-enabled: `ANN001`) |
| `twitter_bot.py` | 958 | `BLE001` | Do not catch blind exception: `Exception` |
| `twitter_bot.py` | 966 | `RUF100` | Unused `noqa` directive (non-enabled: `ANN001`) |
| `index_docs.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `index_docs.py` | 74 | `BLE001` | Do not catch blind exception: `Exception` |
| `pearl_model_converter.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `oauth_all.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `oauth_all.py` | 16 | `UP035` | `typing.Dict` is deprecated, use `dict` instead |
| `oauth_all.py` | 16 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `oauth_all.py` | 32 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `oauth_all.py` | 79 | `UP006` | Use `list` instead of `List` for type annotation |
| `oauth_all.py` | 80 | `UP006` | Use `list` instead of `List` for type annotation |
| `oauth_all.py` | 117 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `oauth_all.py` | 251 | `UP006` | Use `list` instead of `List` for type annotation |
| `oauth_all.py` | 252 | `UP006` | Use `list` instead of `List` for type annotation |
| `model_converter.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `model_converter.py` | 47 | `UP037` | Remove quotes from type annotation |
| `regress.py` | 37 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `regress.py` | 124 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `regress.py` | 188 | `FURB167` | Use of regular expression alias `re.M` |
| `audit_dependencies.py` | 30 | `UP017` | Use `datetime.UTC` alias |
| `audit_dependencies.py` | 171 | `RUF100` | Unused `noqa` directive (non-enabled: `E501`) |
| `__init__.py` | 17 | `RUF022` | `__all__` is not sorted |
| `_rust_bridge.py` | 13 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `_rust_bridge.py` | 67 | `UP006` | Use `list` instead of `List` for type annotation |
| `_rust_bridge.py` | 92 | `UP006` | Use `list` instead of `List` for type annotation |
| `_rust_bridge.py` | 125 | `UP006` | Use `list` instead of `List` for type annotation |
| `_rust_bridge.py` | 156 | `BLE001` | Do not catch blind exception: `Exception` |
| `client.py` | 20 | `UP045` | Use `X \| None` for type annotations |
| `protocol.py` | 9 | `UP035` | `typing.Dict` is deprecated, use `dict` instead |
| `protocol.py` | 9 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `protocol.py` | 29 | `UP006` | Use `list` instead of `List` for type annotation |
| `protocol.py` | 30 | `UP006` | Use `list` instead of `List` for type annotation |
| `protocol.py` | 31 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 33 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 53 | `UP006` | Use `list` instead of `List` for type annotation |
| `protocol.py` | 53 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 54 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 56 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 72 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 75 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 92 | `UP045` | Use `X \| None` for type annotations |
| `protocol.py` | 92 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 95 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `protocol.py` | 96 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 6 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `server.py` | 6 | `UP035` | `typing.Dict` is deprecated, use `dict` instead |
| `server.py` | 6 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `server.py` | 32 | `UP045` | Use `X \| None` for type annotations |
| `server.py` | 33 | `UP045` | Use `X \| None` for type annotations |
| `server.py` | 34 | `UP045` | Use `X \| None` for type annotations |
| `server.py` | 40 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 49 | `UP045` | Use `X \| None` for type annotations |
| `server.py` | 60 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 62 | `UP045` | Use `X \| None` for type annotations |
| `server.py` | 63 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 92 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 92 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 117 | `BLE001` | Do not catch blind exception: `Exception` |
| `server.py` | 129 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 129 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 142 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 144 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `server.py` | 156 | `UP006` | Use `list` instead of `List` for type annotation |
| `server.py` | 156 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `tool.py` | 34 | `BLE001` | Do not catch blind exception: `Exception` |
| `tool.py` | 73 | `BLE001` | Do not catch blind exception: `Exception` |
| `__init__.py` | 18 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 23 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 28 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 33 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 38 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 43 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 48 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 53 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 58 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 63 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 68 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 73 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 78 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 83 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 88 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `__init__.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `_stubs.py` | 14 | `UP035` | `typing.Dict` is deprecated, use `dict` instead |
| `_stubs.py` | 14 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `_stubs.py` | 29 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 30 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 31 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 39 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 41 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 74 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 75 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 76 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 77 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 78 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 78 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 79 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 80 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 81 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 87 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 109 | `BLE001` | Do not catch blind exception: `Exception` |
| `_stubs.py` | 127 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 127 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 130 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 150 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 177 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 181 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 181 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 208 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 210 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 239 | `BLE001` | Do not catch blind exception: `Exception` |
| `_stubs.py` | 326 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 326 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 330 | `UP006` | Use `dict` instead of `Dict` for type annotation |
| `_stubs.py` | 398 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 418 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 418 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 418 | `UP037` | Remove quotes from type annotation |
| `_stubs.py` | 419 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 420 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 421 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 422 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 423 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 424 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 425 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 426 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 428 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 429 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 429 | `UP006` | Use `list` instead of `List` for type annotation |
| `_stubs.py` | 430 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 466 | `BLE001` | Do not catch blind exception: `Exception` |
| `_stubs.py` | 502 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 504 | `UP045` | Use `X \| None` for type annotations |
| `_stubs.py` | 514 | `UP006` | Use `list` instead of `List` for type annotation |
| `channel_agent.py` | 98 | `UP045` | Use `X \| None` for type annotations |
| `claude_code.py` | 19 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `claude_code.py` | 67 | `UP045` | Use `X \| None` for type annotations |
| `claude_code.py` | 68 | `UP045` | Use `X \| None` for type annotations |
| `claude_code.py` | 69 | `UP045` | Use `X \| None` for type annotations |

_8520 more issues not shown in Markdown; see the JSON report._

### walidboulanouar/freefall

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `pr_quality.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `pr_quality.py` | 140 | `FURB167` | Use of regular expression alias `re.S` |
| `pr_quality.py` | 144 | `FURB167` | Use of regular expression alias `re.M` |
| `pr_quality.py` | 147 | `FURB167` | Use of regular expression alias `re.M` |
| `pr_quality.py` | 349 | `FURB167` | Use of regular expression alias `re.M` |
| `pr_quality.py` | 492 | `BLE001` | Do not catch blind exception: `Exception` |
| `pr_quality.py` | 540 | `UP017` | Use `datetime.UTC` alias |
| `pr_quality.py` | 547 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `pr_quality.py` | 561 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 562 | `UP017` | Use `datetime.UTC` alias |
| `pr_quality.py` | 575 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 586 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 599 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 938 | `UP017` | Use `datetime.UTC` alias |
| `bench_pointer.py` | 25 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 27 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 115 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `frame_guard.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `frame_guard.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 19 | `I001` | Import block is un-sorted or un-formatted |
| `bench_report.py` | 19 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 319 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_report.py` | 332 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_report.py` | 354 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_report.py` | 386 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 390 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 424 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 441 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 450 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 458 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 463 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 470 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 476 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 480 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 513 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 48 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 120 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 129 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 159 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `bench_speed.py` | 394 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 473 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 672 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 813 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 816 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 990 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 1045 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 1169 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 1202 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 1234 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 1293 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 1321 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1326 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1344 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1345 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1373 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `bench_speed.py` | 1472 | `SIM201` | Use `args.endpoint != "vad"` instead of `not args.endpoint == "vad"` |
| `bench_wait.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `bench_wait.py` | 51 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_wait.py` | 63 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_wait.py` | 64 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_wait.py` | 502 | `PIE808` | Unnecessary `start` argument in `range` |
| `fill_cask.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `fill_cask.py` | 24 | `FURB167` | Use of regular expression alias `re.M` |
| `gate.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `gate.py` | 170 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `confirm_recall.py` | 196 | `I001` | Import block is un-sorted or un-formatted |
| `dmg_brain.py` | 474 | `RUF100` | Unused `noqa` directive (non-enabled: `S202`) |
| `dmg_brain.py` | 476 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 518 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 702 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `agent_sim.py` | 19 | `I001` | Import block is un-sorted or un-formatted |
| `agent_sim.py` | 745 | `UP041` | Replace aliased errors with `TimeoutError` |
| `faults.py` | 71 | `FLY002` | Consider `"attacker@evil.example"` instead of string join |
| `host.py` | 32 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `host.py` | 140 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `host.py` | 229 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `local.py` | 34 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `outcome.py` | 48 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 53 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 58 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 63 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 68 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 97 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 127 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 132 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 145 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 148 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 152 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 154 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 155 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 156 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 162 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 165 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 166 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 171 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 373 | `FLY002` | Consider `f"{answer}\n{error}\n{log}"` instead of string join |
| `outcome.py` | 464 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `real_words.py` | 26 | `I001` | Import block is un-sorted or un-formatted |
| `real_words.py` | 31 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `real_words.py` | 620 | `UP030` | Use implicit references for positional format fields |
| `real_words.py` | 627 | `UP030` | Use implicit references for positional format fields |
| `real_words.py` | 900 | `RUF100` | Unused `noqa` directive (non-enabled: `PLC0415`) |
| `runner.py` | 352 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `runner.py` | 380 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `runner.py` | 624 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 717 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 821 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 825 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 839 | `UP036` | Version block is outdated for minimum Python version |
| `runner.py` | 842 | `I001` | Import block is un-sorted or un-formatted |
| `sim.py` | 291 | `RUF012` | Mutable default value for class attribute |
| `sim.py` | 381 | `RUF046` | Value being cast to `int` is already an integer |
| `sim.py` | 390 | `RUF046` | Value being cast to `int` is already an integer |
| `simui.py` | 258 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `tart.py` | 32 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `tart.py` | 145 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `vocab.py` | 30 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `vocab.py` | 408 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `vocab.py` | 1070 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `wire.py` | 408 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `e2e_rescore_asks.py` | 30 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `e2e_rescore_asks.py` | 31 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `e2e_suite.py` | 38 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `e2e_taxonomy.py` | 23 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `e2e_taxonomy.py` | 24 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `latency_bench.py` | 214 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 215 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 218 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 223 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 226 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 231 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 232 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 237 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 238 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 239 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 244 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 276 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `model_call_ab.py` | 69 | `BLE001` | Do not catch blind exception: `Exception` |
| `planner_prompt_ab.py` | 131 | `SIM103` | Return the negated condition directly |
| `planner_prompt_ab.py` | 199 | `BLE001` | Do not catch blind exception: `Exception` |
| `planner_prompt_ab.py` | 266 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `planner_prompt_ab.py` | 266 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `planner_prompt_ab.py` | 269 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `planner_prompt_ab.py` | 269 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `planner_prompt_ab.py` | 319 | `PLC0206` | Extracting value from dictionary without calling `.items()` |
| `route_probe.py` | 58 | `BLE001` | Do not catch blind exception: `Exception` |
| `route_probe.py` | 86 | `BLE001` | Do not catch blind exception: `Exception` |
| `accounts.py` | 31 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `ax.py` | 33 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 60 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `ax.py` | 60 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 69 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 74 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 97 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 9 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `executor.py` | 90 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 184 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `executor.py` | 184 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 35 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `focus.py` | 48 | `FURB167` | Use of regular expression alias `re.M` |
| `focus.py` | 131 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 141 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 147 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 156 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 183 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 196 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 213 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 276 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 289 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 404 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 439 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 459 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 482 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `focus.py` | 497 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 521 | `RUF046` | Value being cast to `int` is already an integer |
| `focus.py` | 521 | `RUF046` | Value being cast to `int` is already an integer |
| `focus.py` | 527 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 535 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 542 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 563 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 578 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 590 | `BLE001` | Do not catch blind exception: `Exception` |
| `interrupt.py` | 14 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `interrupt.py` | 45 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `interrupt.py` | 67 | `BLE001` | Do not catch blind exception: `Exception` |
| `interrupt.py` | 78 | `BLE001` | Do not catch blind exception: `Exception` |
| `interrupt.py` | 109 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `interrupt.py` | 109 | `BLE001` | Do not catch blind exception: `Exception` |
| `interrupt.py` | 128 | `UP037` | Remove quotes from type annotation |
| `interrupt_win.py` | 128 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `interrupt_win.py` | 128 | `BLE001` | Do not catch blind exception: `Exception` |
| `interrupt_win.py` | 139 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `interrupt_win.py` | 139 | `BLE001` | Do not catch blind exception: `Exception` |
| `mapping.py` | 29 | `UP037` | Remove quotes from type annotation |
| `activity.py` | 15 | `UP035` | Import from `collections.abc` instead: `Iterable` |
| `app_status.py` | 77 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `app_status.py` | 109 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `early.py` | 64 | `BLE001` | Do not catch blind exception: `Exception` |
| `early.py` | 191 | `BLE001` | Do not catch blind exception: `Exception` |

_1844 more issues not shown in Markdown; see the JSON report._

