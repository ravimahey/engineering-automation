# Trending Python Repos: Lint Report (2026-12-14)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 549 | `UP031` (361), `RUF059` (34), `RUF100` (29) | 35 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 1 | `I001` (1) | 1 |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 134 | `I001` (31), `C408` (29), `B023` (15) | 35 |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 555 | `I001` (164), `RUF059` (126), `PLW1510` (57) | 175 |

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
| `cli.py` | 202 | `UP031` | Use format specifiers instead of percent format |

_349 more issues not shown in Markdown; see the JSON report._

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
| `browser.py` | 8 | `I001` | Import block is un-sorted or un-formatted |
| `browser.py` | 115 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `browser.py` | 136 | `PLW1509` | `preexec_fn` argument is unsafe when using threads |
| `cli.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 12 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 13 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 13 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 13 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 14 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 15 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 16 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 16 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 17 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 18 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 19 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 20 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 23 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 25 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 25 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 26 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 27 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 27 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `clock.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 137 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 159 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 221 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `commands.py` | 236 | `PLC3002` | Lambda expression called directly. Execute the expression inline instead. |
| `formcheck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `formcheck.py` | 129 | `I001` | Import block is un-sorted or un-formatted |
| `inbound.py` | 52 | `UP031` | Use format specifiers instead of percent format |
| `inbound.py` | 52 | `SIM905` | Consider using a list literal instead of `str.split` |
| `inbound.py` | 115 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 158 | `FURB167` | Use of regular expression alias `re.M` |
| `inbound.py` | 269 | `S112` | `try`-`except`-`continue` detected, consider logging the exception |
| `inbound.py` | 269 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 283 | `BLE001` | Do not catch blind exception: `Exception` |
| `intro.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `intro.py` | 130 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 157 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 162 | `UP031` | Use format specifiers instead of percent format |
| `mcp_server.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 18 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 23 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 30 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 39 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 149 | `BLE001` | Do not catch blind exception: `Exception` |
| `mcp_server.py` | 162 | `BLE001` | Do not catch blind exception: `Exception` |
| `menu.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `menu.py` | 53 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 54 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 57 | `B023` | Function definition does not bind loop variable `number` |
| `outbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `outbound.py` | 42 | `FURB167` | Use of regular expression alias `re.I` |
| `persona.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `registry.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `registry.py` | 194 | `BLE001` | Do not catch blind exception: `Exception` |
| `replies.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `replies.py` | 15 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 20 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 34 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 45 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 185 | `SIM905` | Consider using a list literal instead of `str.split` |
| `replies.py` | 260 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 262 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 413 | `FURB167` | Use of regular expression alias `re.I` |
| `roster.py` | 62 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `roster.py` | 62 | `BLE001` | Do not catch blind exception: `Exception` |
| `storage.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `storage.py` | 117 | `SIM115` | Use a context manager for opening files |
| `tracker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `tracker.py` | 101 | `B023` | Function definition does not bind loop variable `ref` |
| `tracker.py` | 226 | `BLE001` | Do not catch blind exception: `Exception` |
| `tracker.py` | 236 | `BLE001` | Do not catch blind exception: `Exception` |
| `support.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_agent_intro.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `test_broker_list.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cli.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_formcheck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_formcheck.py` | 117 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_formcheck.py` | 119 | `B023` | Function definition does not bind loop variable `page` |
| `test_formcheck.py` | 126 | `B023` | Function definition does not bind loop variable `search` |
| `test_formcheck.py` | 194 | `B023` | Function definition does not bind loop variable `odd` |
| `test_formcheck.py` | 238 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_formcheck.py` | 241 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_hardening.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_launcher.py` | 23 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_letters.py` | 30 | `C401` | Unnecessary generator (rewrite as a set comprehension) |
| `test_letters.py` | 41 | `UP012` | Unnecessary UTF-8 `encoding` argument to `encode` |
| `test_navigation.py` | 84 | `UP020` | Use builtin `open` |
| `test_navigation.py` | 84 | `SIM115` | Use a context manager for opening files |
| `test_navigation.py` | 86 | `UP012` | Unnecessary UTF-8 `encoding` argument to `encode` |
| `test_password.py` | 4 | `I001` | Import block is un-sorted or un-formatted |
| `test_persona.py` | 4 | `I001` | Import block is un-sorted or un-formatted |
| `test_persona.py` | 24 | `RUF012` | Mutable default value for class attribute |
| `test_persona.py` | 149 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_persona.py` | 285 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_persona.py` | 290 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_profile.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_profile.py` | 121 | `B023` | Function definition does not bind loop variable `prompts` |
| `test_profile.py` | 122 | `B023` | Function definition does not bind loop variable `answers` |
| `test_replies.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_replies.py` | 194 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_reply_only.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_repository.py` | 15 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_requests.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_safekeeping.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_safekeeping.py` | 28 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_safekeeping.py` | 57 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_safekeeping.py` | 60 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 48 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 95 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 95 | `B023` | Function definition does not bind loop variable `answers` |
| `test_sending.py` | 96 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 118 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 118 | `B023` | Function definition does not bind loop variable `answers` |
| `test_sending.py` | 119 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 264 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 287 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 301 | `UP012` | Unnecessary call to `encode` as UTF-8 |
| `test_sending.py` | 305 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 324 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |

### microsoft/FreeHand

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `ci.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `ci.py` | 90 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `npm_audit.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `npm_audit.py` | 43 | `UP031` | Use format specifiers instead of percent format |
| `npm_audit.py` | 50 | `UP031` | Use format specifiers instead of percent format |
| `npm_audit.py` | 53 | `UP031` | Use format specifiers instead of percent format |
| `npm_audit.py` | 57 | `UP031` | Use format specifiers instead of percent format |
| `npm_audit.py` | 63 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `npm_audit.py` | 74 | `UP031` | Use format specifiers instead of percent format |
| `render-icons.py` | 6 | `I001` | Import block is un-sorted or un-formatted |
| `model-icons.py` | 18 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `model-metadata.py` | 19 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `acp.py` | 18 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `acp.py` | 279 | `BLE001` | Do not catch blind exception: `Exception` |
| `acp_mcp.py` | 22 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `acp_mcp.py` | 38 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 48 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 89 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 108 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 132 | `PYI034` | `__enter__` methods in classes like `Remote` usually return `self` at runtime |
| `acp_mcp.py` | 135 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `acp_mcp.py` | 268 | `UP041` | Replace aliased errors with `TimeoutError` |
| `acp_mcp.py` | 289 | `BLE001` | Do not catch blind exception: `Exception` |
| `acp_mcp.py` | 322 | `BLE001` | Do not catch blind exception: `Exception` |
| `acp_mcp.py` | 331 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 115 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `cli.py` | 344 | `UP031` | Use format specifiers instead of percent format |
| `cli.py` | 733 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 755 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 1030 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `cli.py` | 1143 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `connections.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `connections.py` | 351 | `BLE001` | Do not catch blind exception: `Exception` |
| `control.py` | 20 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `control.py` | 277 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `control.py` | 1072 | `I001` | Import block is un-sorted or un-formatted |
| `copilot_bridge.py` | 6 | `I001` | Import block is un-sorted or un-formatted |
| `copilot_bridge.py` | 13 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `copilot_bridge.py` | 268 | `I001` | Import block is un-sorted or un-formatted |
| `copilot_bridge.py` | 303 | `BLE001` | Do not catch blind exception: `Exception` |
| `export.py` | 15 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `export.py` | 49 | `PIE808` | Unnecessary `start` argument in `range` |
| `export.py` | 271 | `PIE810` | Call `startswith` once with a `tuple` |
| `hooks.py` | 82 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `html_preview.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `inputs.py` | 12 | `UP035` | Import from `collections.abc` instead: `Iterable` |
| `inputs.py` | 31 | `FURB167` | Use of regular expression alias `re.I` |
| `inputs.py` | 58 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 93 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 165 | `FURB122` | Use of `f.write` in a for loop |
| `inputs.py` | 219 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 223 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 230 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 232 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 234 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 237 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `inputs.py` | 250 | `FURB167` | Use of regular expression alias `re.I` |
| `harbor.py` | 202 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `harbor.py` | 207 | `RUF100` | Unused `noqa` directive (unused: `BLE001`) |
| `harbor.py` | 216 | `RUF100` | Unused `noqa` directive (unused: `BLE001`) |
| `limits.py` | 25 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `limits.py` | 72 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `mcp.py` | 222 | `PYI034` | `__enter__` methods in classes like `Client` usually return `self` at runtime |
| `mcp.py` | 222 | `UP037` | Remove quotes from type annotation |
| `mcp.py` | 234 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `mcp.py` | 376 | `UP041` | Replace aliased errors with `TimeoutError` |
| `mcp.py` | 461 | `PYI034` | `__enter__` methods in classes like `PersistentClient` usually return `self` at runtime |
| `mcp.py` | 461 | `UP037` | Remove quotes from type annotation |
| `mcp.py` | 465 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `modelicons.py` | 68 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `modelmetadata.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `agent.py` | 46 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterator` |
| `agent.py` | 54 | `I001` | Import block is un-sorted or un-formatted |
| `agent.py` | 62 | `I001` | Import block is un-sorted or un-formatted |
| `agent.py` | 62 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 63 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 64 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 65 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 66 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 67 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 371 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 566 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 568 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 580 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 638 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 638 | `FURB167` | Use of regular expression alias `re.S` |
| `agent.py` | 782 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 797 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 813 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 821 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 903 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `agent.py` | 1337 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `agent.py` | 1565 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 1577 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `agent.py` | 1744 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1767 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1782 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1797 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1902 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `auth.py` | 28 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterator` |
| `calltrace.py` | 33 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `calltrace.py` | 135 | `SIM115` | Use a context manager for opening files |
| `compaction.py` | 63 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `compaction.py` | 80 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `compaction.py` | 254 | `FURB167` | Use of regular expression alias `re.I` |
| `compaction.py` | 261 | `FURB167` | Use of regular expression alias `re.I` |
| `copilot.py` | 14 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `progress.py` | 5 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `providers.py` | 40 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterator` |
| `providers.py` | 46 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `providers.py` | 47 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `providers.py` | 92 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `providers.py` | 552 | `PYI034` | `__enter__` methods in classes like `_SocketTracker` usually return `self` at runtime |
| `providers.py` | 558 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `providers.py` | 625 | `PYI034` | `__enter__` methods in classes like `_StallWatch` usually return `self` at runtime |
| `providers.py` | 628 | `PYI036` | The first argument in `__exit__` should be annotated with `object` or `type[BaseException] \| None` |
| `providers.py` | 628 | `PYI036` | The second argument in `__exit__` should be annotated with `object` or `BaseException \| None` |
| `providers.py` | 628 | `PYI036` | The third argument in `__exit__` should be annotated with `object` or `types.TracebackType \| None` |
| `providers.py` | 711 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `providers.py` | 737 | `FURB167` | Use of regular expression alias `re.I` |
| `providers.py` | 1582 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `wsclient.py` | 16 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `wsclient.py` | 63 | `UP012` | Unnecessary UTF-8 `encoding` argument to `encode` |
| `server.py` | 15 | `I001` | Import block is un-sorted or un-formatted |
| `server.py` | 227 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `server.py` | 523 | `BLE001` | Do not catch blind exception: `Exception` |
| `server.py` | 631 | `BLE001` | Do not catch blind exception: `Exception` |
| `server.py` | 695 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `session.py` | 17 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `session.py` | 211 | `FURB188` | Prefer `str.removesuffix()` over conditionally replacing with slice. |
| `session.py` | 835 | `FURB167` | Use of regular expression alias `re.I` |
| `session.py` | 850 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `session.py` | 940 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 158 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 202 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 215 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 365 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 388 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `stats.py` | 14 | `UP035` | Import from `collections.abc` instead: `Iterable` |
| `style.py` | 84 | `PIE810` | Call `endswith` once with a `tuple` |
| `style.py` | 140 | `UP037` | Remove quotes from type annotation |
| `style.py` | 143 | `I001` | Import block is un-sorted or un-formatted |
| `style.py` | 158 | `UP037` | Remove quotes from type annotation |
| `suggestions.py` | 8 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `terminal_theme.py` | 5 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `terminal_theme.py` | 44 | `SIM114` | Combine `if` branches using logical `or` operator |
| `tui.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `tui.py` | 17 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `tui.py` | 91 | `PERF101` | Do not cast an iterable to `list` before iterating over it |
| `tui.py` | 182 | `PIE807` | Prefer `list` over useless lambda |
| `tui.py` | 742 | `UP037` | Remove quotes from type annotation |
| `tui.py` | 840 | `I001` | Import block is un-sorted or un-formatted |
| `tui.py` | 869 | `ASYNC230` | Async functions should not open files with blocking methods like `open` |
| `tui.py` | 871 | `FURB188` | Prefer `str.removesuffix()` over conditionally replacing with slice. |
| `tui.py` | 1278 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `tui.py` | 1383 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `ui.py` | 8 | `I001` | Import block is un-sorted or un-formatted |
| `ui.py` | 361 | `RUF012` | Mutable default value for class attribute |
| `ui.py` | 608 | `FURB167` | Use of regular expression alias `re.S` |
| `ui.py` | 681 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `ui.py` | 1274 | `RUF012` | Mutable default value for class attribute |
| `ui.py` | 1649 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `ui.py` | 1978 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `ui.py` | 2639 | `I001` | Import block is un-sorted or un-formatted |
| `ui.py` | 3148 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `ui.py` | 3206 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `ui.py` | 3249 | `PIE810` | Call `startswith` once with a `tuple` |
| `ui.py` | 3257 | `FURB167` | Use of regular expression alias `re.M` |
| `ui.py` | 3257 | `FURB167` | Use of regular expression alias `re.S` |
| `ui.py` | 3281 | `RUF012` | Mutable default value for class attribute |
| `usercommands.py` | 21 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `usercommands.py` | 26 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `workbench.py` | 79 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `workbench.py` | 362 | `I001` | Import block is un-sorted or un-formatted |
| `workbench_state.py` | 8 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `acp_sdk_smoke.py` | 6 | `I001` | Import block is un-sorted or un-formatted |
| `acp_sdk_smoke.py` | 27 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `conftest.py` | 77 | `BLE001` | Do not catch blind exception: `Exception` |
| `fake_ws.py` | 96 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `fakes.py` | 140 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_acp.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_acp.py` | 184 | `I001` | Import block is un-sorted or un-formatted |
| `test_acp.py` | 210 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_acp.py` | 452 | `I001` | Import block is un-sorted or un-formatted |
| `test_acp.py` | 516 | `I001` | Import block is un-sorted or un-formatted |
| `test_anthropic_images.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_auth.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_azure.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_bedrock.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_brand_assets.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_browser_driver.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_browser_harness.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_calltrace.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_calltrace.py` | 68 | `I001` | Import block is un-sorted or un-formatted |
| `test_chat_images.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_ci.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_ci.py` | 195 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_ci.py` | 215 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_ci.py` | 253 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_ci.py` | 262 | `PLW1510` | `subprocess.run` without explicit `check` argument |

_355 more issues not shown in Markdown; see the JSON report._

