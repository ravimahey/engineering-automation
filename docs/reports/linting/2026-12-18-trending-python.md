# Trending Python Repos: Lint Report (2026-12-18)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 550 | `UP031` (361), `RUF059` (34), `RUF100` (29) | 35 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 1 | `I001` (1) | 1 |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 182 | `I001` (37), `ISC004` (37), `C408` (31) | 44 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 981 | `C408` (263), `RUF059` (189), `I001` (105) | 208 |

## Details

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
| `test_features_code_remove.py` | 56 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 62 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 76 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_code_remove.py` | 80 | `RUF059` | Unpacked variable `data` is never used |
| `test_features_code_remove.py` | 85 | `RUF012` | Mutable default value for class attribute |
| `test_features_code_remove.py` | 118 | `RUF059` | Unpacked variable `out` is never used |
| `test_features_code_remove.py` | 132 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 147 | `RUF059` | Unpacked variable `c` is never used |
| `test_features_code_remove.py` | 156 | `RUF059` | Unpacked variable `c` is never used |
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
| `cli.py` | 83 | `UP031` | Use format specifiers instead of percent format |
| `cli.py` | 153 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 189 | `UP031` | Use format specifiers instead of percent format |
| `cli.py` | 191 | `UP031` | Use format specifiers instead of percent format |

_350 more issues not shown in Markdown; see the JSON report._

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

### baidu/Unlimited-SVG

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `infer_hf.py` | 1 | `I001` | Import block is un-sorted or un-formatted |

### gary23w/f-ck_data_brokers

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `fuck_data_brokers.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `cli.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 12 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 13 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 14 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 15 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 16 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 16 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 16 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 17 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 17 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 17 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 18 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 19 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 19 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 20 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 23 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 27 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 28 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 29 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 31 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 31 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 33 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 33 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 36 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 36 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 36 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `clock.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `cloudmail.py` | 83 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `commands.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 146 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 169 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 334 | `PLC3002` | Lambda expression called directly. Execute the expression inline instead. |
| `commands.py` | 580 | `SIM210` | Use `bool(...)` instead of `True if ... else False` |
| `formcheck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `inbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `inbound.py` | 62 | `UP031` | Use format specifiers instead of percent format |
| `inbound.py` | 62 | `SIM905` | Consider using a list literal instead of `str.split` |
| `inbound.py` | 186 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 237 | `FURB167` | Use of regular expression alias `re.M` |
| `inbound.py` | 290 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 373 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 417 | `S112` | `try`-`except`-`continue` detected, consider logging the exception |
| `inbound.py` | 417 | `BLE001` | Do not catch blind exception: `Exception` |
| `intro.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `intro.py` | 130 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 157 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 162 | `UP031` | Use format specifiers instead of percent format |
| `laws.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `laws.py` | 336 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `laws.py` | 363 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mailsettings.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 18 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 21 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 25 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 35 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 44 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 188 | `BLE001` | Do not catch blind exception: `Exception` |
| `mcp_server.py` | 201 | `BLE001` | Do not catch blind exception: `Exception` |
| `menu.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `menu.py` | 54 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 55 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 58 | `B023` | Function definition does not bind loop variable `number` |
| `outbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `outbound.py` | 37 | `FURB167` | Use of regular expression alias `re.I` |
| `registry.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `registry.py` | 198 | `BLE001` | Do not catch blind exception: `Exception` |
| `replies.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `replies.py` | 35 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 40 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 48 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 71 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 79 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 90 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 262 | `SIM905` | Consider using a list literal instead of `str.split` |
| `replies.py` | 344 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 346 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 461 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 467 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 514 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 554 | `FURB167` | Use of regular expression alias `re.I` |
| `roster.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `roster.py` | 98 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `roster.py` | 98 | `BLE001` | Do not catch blind exception: `Exception` |
| `storage.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `storage.py` | 158 | `SIM115` | Use a context manager for opening files |
| `tracker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `tracker.py` | 144 | `B023` | Function definition does not bind loop variable `ref` |
| `tracker.py` | 357 | `BLE001` | Do not catch blind exception: `Exception` |
| `tracker.py` | 371 | `BLE001` | Do not catch blind exception: `Exception` |
| `vault.py` | 27 | `UP022` | Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE` |
| `support.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_agent_intro.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `test_avoid_apps.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_broker_list.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cli.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cloudmail.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cloudmail.py` | 69 | `UP031` | Use format specifiers instead of percent format |
| `test_cloudmail.py` | 174 | `UP031` | Use format specifiers instead of percent format |
| `test_cloudmail.py` | 178 | `UP031` | Use format specifiers instead of percent format |
| `test_form_problem.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_formcheck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_formcheck.py` | 117 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_formcheck.py` | 119 | `B023` | Function definition does not bind loop variable `page` |
| `test_formcheck.py` | 139 | `B023` | Function definition does not bind loop variable `search` |
| `test_formcheck.py` | 207 | `B023` | Function definition does not bind loop variable `odd` |
| `test_formcheck.py` | 251 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_formcheck.py` | 254 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_hardening.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_hardening.py` | 73 | `PIE807` | Prefer `dict` over useless lambda |
| `test_hardening.py` | 101 | `PIE807` | Prefer `dict` over useless lambda |
| `test_hardening.py` | 138 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_inbox.py` | 191 | `RUF059` | Unpacked variable `calls` is never used |
| `test_launcher.py` | 23 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_letters.py` | 38 | `C401` | Unnecessary generator (rewrite as a set comprehension) |
| `test_letters.py` | 49 | `UP012` | Unnecessary UTF-8 `encoding` argument to `encode` |
| `test_letters.py` | 221 | `UP017` | Use `datetime.UTC` alias |
| `test_letters.py` | 242 | `UP017` | Use `datetime.UTC` alias |
| `test_letters.py` | 338 | `UP017` | Use `datetime.UTC` alias |
| `test_mailsettings.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_navigation.py` | 84 | `UP020` | Use builtin `open` |
| `test_navigation.py` | 84 | `SIM115` | Use a context manager for opening files |
| `test_navigation.py` | 86 | `UP012` | Unnecessary UTF-8 `encoding` argument to `encode` |
| `test_partial_confirmations.py` | 26 | `FLY002` | Consider `f'{FIRST}, {SECOND}, {THIRD}'` instead of string join |
| `test_password.py` | 4 | `I001` | Import block is un-sorted or un-formatted |
| `test_profile.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_profile.py` | 123 | `B023` | Function definition does not bind loop variable `prompts` |
| `test_profile.py` | 124 | `B023` | Function definition does not bind loop variable `answers` |
| `test_replies.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_replies.py` | 244 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 561 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 847 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 852 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 854 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 861 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 863 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 869 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 872 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 874 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 880 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 882 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 887 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 963 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 966 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 968 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 970 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 972 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 974 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 977 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 979 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 981 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 990 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_reply_only.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_repository.py` | 15 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_requests.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_safekeeping.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_safekeeping.py` | 29 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_safekeeping.py` | 106 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_safekeeping.py` | 158 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_safekeeping.py` | 161 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 49 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 98 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 98 | `B023` | Function definition does not bind loop variable `answers` |
| `test_sending.py` | 99 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 122 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 122 | `B023` | Function definition does not bind loop variable `answers` |
| `test_sending.py` | 123 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 268 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 291 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 305 | `UP012` | Unnecessary call to `encode` as UTF-8 |
| `test_sending.py` | 309 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 328 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_simplelogin.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_warning.py` | 3 | `I001` | Import block is un-sorted or un-formatted |

### walidboulanouar/freefall

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `bench_pointer.py` | 25 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 27 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 115 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `frame_guard.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `frame_guard.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 19 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 256 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_report.py` | 269 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_report.py` | 291 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_report.py` | 323 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 357 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 374 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 384 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 391 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 397 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 401 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 197 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 239 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 423 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 548 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 551 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 606 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 652 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 734 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `bench_speed.py` | 779 | `SIM201` | Use `args.endpoint != "vad"` instead of `not args.endpoint == "vad"` |
| `fill_cask.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `fill_cask.py` | 24 | `FURB167` | Use of regular expression alias `re.M` |
| `gate.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `dmg_brain.py` | 392 | `RUF100` | Unused `noqa` directive (non-enabled: `S202`) |
| `dmg_brain.py` | 394 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 429 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 613 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `accounts.py` | 31 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `ax.py` | 33 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 60 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `ax.py` | 60 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 69 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 74 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 97 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 8 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `executor.py` | 87 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 167 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `executor.py` | 167 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 27 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `focus.py` | 40 | `FURB167` | Use of regular expression alias `re.M` |
| `focus.py` | 70 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 80 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 86 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 95 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 111 | `BLE001` | Do not catch blind exception: `Exception` |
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
| `app_status.py` | 55 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `app_status.py` | 83 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `early.py` | 64 | `BLE001` | Do not catch blind exception: `Exception` |
| `early.py` | 176 | `BLE001` | Do not catch blind exception: `Exception` |
| `local_speech.py` | 28 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterable` |
| `sources.py` | 11 | `UP035` | Import from `collections.abc` instead: `AsyncIterator` |
| `voice.py` | 17 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Awaitable`, `Callable` |
| `voice.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 132 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 224 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 237 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 239 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 311 | `SIM113` | Use `enumerate()` for index variable `seq` in `for` loop |
| `bench_live.py` | 683 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 696 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `__init__.py` | 6 | `RUF022` | `__all__` is not sorted |
| `loop.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `loop.py` | 18 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `loop.py` | 66 | `FURB167` | Use of regular expression alias `re.I` |
| `loop.py` | 587 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 600 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 621 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1005 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1005 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 1012 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1012 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 1659 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1667 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1760 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `loop.py` | 1977 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1977 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2261 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2439 | `RUF059` | Unpacked variable `stopped` is never used |
| `loop.py` | 2440 | `BLE001` | Do not catch blind exception: `Exception` |
| `prompt.py` | 16 | `FURB167` | Use of regular expression alias `re.I` |
| `prompt.py` | 366 | `PERF402` | Use `list` or `list.copy` to create a copy of a list |
| `backends.py` | 153 | `BLE001` | Do not catch blind exception: `Exception` |
| `backends.py` | 158 | `BLE001` | Do not catch blind exception: `Exception` |
| `capturer.py` | 7 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `capturer.py` | 89 | `BLE001` | Do not catch blind exception: `Exception` |
| `capturer.py` | 99 | `UP037` | Remove quotes from type annotation |
| `displays.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `N813`) |
| `ring.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `catalog.py` | 26 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `catalog.py` | 66 | `UP017` | Use `datetime.UTC` alias |
| `catalog.py` | 212 | `SIM115` | Use a context manager for opening files |
| `cli.py` | 172 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 186 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 200 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `cli.py` | 204 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 255 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 266 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 306 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 328 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 363 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 417 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `cli.py` | 680 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `cli.py` | 789 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 942 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1066 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1130 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 1201 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1269 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1319 | `PERF402` | Use `list` or `list.copy` to create a copy of a list |
| `cli.py` | 1375 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1388 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `cli.py` | 1606 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1617 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 118 | `FURB167` | Use of regular expression alias `re.S` |
| `commands.py` | 143 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `commands.py` | 176 | `UP037` | Remove quotes from type annotation |
| `commands.py` | 180 | `UP037` | Remove quotes from type annotation |
| `commands.py` | 188 | `UP037` | Remove quotes from type annotation |
| `commands.py` | 220 | `UP007` | Use `X \| Y` for type annotations |
| `commands.py` | 367 | `PIE810` | Call `startswith` once with a `tuple` |
| `commands.py` | 403 | `FURB167` | Use of regular expression alias `re.S` |
| `config.py` | 405 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `__init__.py` | 26 | `RUF022` | `__all__` is not sorted |
| `base.py` | 18 | `UP035` | Import from `collections.abc` instead: `Sequence` |
| `base.py` | 22 | `RUF022` | `__all__` is not sorted |
| `fake.py` | 6 | `UP035` | Import from `collections.abc` instead: `Sequence` |
| `gemini_decisions.py` | 93 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `gemini_decisions.py` | 99 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `jev.py` | 37 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `jev.py` | 41 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `local.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `local.py` | 12 | `UP035` | Import from `collections.abc` instead: `Sequence` |
| `local.py` | 34 | `FURB167` | Use of regular expression alias `re.I` |
| `local.py` | 44 | `FURB167` | Use of regular expression alias `re.I` |
| `local.py` | 46 | `FURB167` | Use of regular expression alias `re.I` |
| `local.py` | 50 | `FURB167` | Use of regular expression alias `re.I` |
| `local.py` | 80 | `FURB167` | Use of regular expression alias `re.I` |
| `local.py` | 101 | `FURB167` | Use of regular expression alias `re.I` |
| `structured.py` | 35 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `structured.py` | 49 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `structured.py` | 55 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `draw.py` | 389 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `elements.py` | 165 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `first_model.py` | 36 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `instant.py` | 29 | `I001` | Import block is un-sorted or un-formatted |
| `instant.py` | 52 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 54 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 56 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 59 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 62 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 69 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 71 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 72 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 73 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 74 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 75 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 94 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 160 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 214 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 245 | `FURB167` | Use of regular expression alias `re.S` |
| `instant.py` | 279 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 280 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 281 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 341 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 342 | `FURB167` | Use of regular expression alias `re.I` |
| `__init__.py` | 13 | `RUF022` | `__all__` is not sorted |
| `agent.py` | 410 | `S112` | `try`-`except`-`continue` detected, consider logging the exception |
| `agent.py` | 410 | `BLE001` | Do not catch blind exception: `Exception` |
| `agent.py` | 443 | `BLE001` | Do not catch blind exception: `Exception` |
| `agent.py` | 584 | `BLE001` | Do not catch blind exception: `Exception` |
| `agent.py` | 603 | `BLE001` | Do not catch blind exception: `Exception` |
| `base.py` | 12 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Sequence` |
| `base.py` | 19 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 20 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 23 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 25 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 27 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 28 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 29 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 48 | `UP037` | Remove quotes from type annotation |

_781 more issues not shown in Markdown; see the JSON report._

