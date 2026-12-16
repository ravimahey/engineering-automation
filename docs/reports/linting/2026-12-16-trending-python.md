# Trending Python Repos: Lint Report (2026-12-16)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 549 | `UP031` (361), `RUF059` (34), `RUF100` (29) | 35 |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 1 | `I001` (1) | 1 |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 176 | `I001` (36), `ISC004` (35), `C408` (30) | 43 |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 571 | `I001` (170), `RUF059` (128), `PLW1510` (61) | 181 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 866 | `C408` (242), `RUF059` (179), `I001` (91) | 174 |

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
| `cli.py` | 26 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 27 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 28 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 29 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 29 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 31 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 35 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 35 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 35 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `clock.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `cloudmail.py` | 80 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `commands.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 146 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 169 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 297 | `PLC3002` | Lambda expression called directly. Execute the expression inline instead. |
| `commands.py` | 541 | `SIM210` | Use `bool(...)` instead of `True if ... else False` |
| `formcheck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `inbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `inbound.py` | 62 | `UP031` | Use format specifiers instead of percent format |
| `inbound.py` | 62 | `SIM905` | Consider using a list literal instead of `str.split` |
| `inbound.py` | 144 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 187 | `FURB167` | Use of regular expression alias `re.M` |
| `inbound.py` | 291 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 331 | `S112` | `try`-`except`-`continue` detected, consider logging the exception |
| `inbound.py` | 331 | `BLE001` | Do not catch blind exception: `Exception` |
| `intro.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `intro.py` | 130 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 157 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 162 | `UP031` | Use format specifiers instead of percent format |
| `laws.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `laws.py` | 331 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `laws.py` | 358 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mailsettings.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 18 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 23 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 32 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 41 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 171 | `BLE001` | Do not catch blind exception: `Exception` |
| `mcp_server.py` | 184 | `BLE001` | Do not catch blind exception: `Exception` |
| `menu.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `menu.py` | 54 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 55 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 58 | `B023` | Function definition does not bind loop variable `number` |
| `outbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `outbound.py` | 37 | `FURB167` | Use of regular expression alias `re.I` |
| `registry.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `registry.py` | 198 | `BLE001` | Do not catch blind exception: `Exception` |
| `replies.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `replies.py` | 27 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 31 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 39 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 55 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 63 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 74 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 240 | `SIM905` | Consider using a list literal instead of `str.split` |
| `replies.py` | 320 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 322 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 430 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 477 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 517 | `FURB167` | Use of regular expression alias `re.I` |
| `roster.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `roster.py` | 98 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `roster.py` | 98 | `BLE001` | Do not catch blind exception: `Exception` |
| `storage.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `storage.py` | 158 | `SIM115` | Use a context manager for opening files |
| `tracker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `tracker.py` | 128 | `B023` | Function definition does not bind loop variable `ref` |
| `tracker.py` | 341 | `BLE001` | Do not catch blind exception: `Exception` |
| `tracker.py` | 353 | `BLE001` | Do not catch blind exception: `Exception` |
| `vault.py` | 27 | `UP022` | Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE` |
| `support.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_agent_intro.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `test_avoid_apps.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_broker_list.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cli.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cloudmail.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_cloudmail.py` | 69 | `UP031` | Use format specifiers instead of percent format |
| `test_cloudmail.py` | 154 | `UP031` | Use format specifiers instead of percent format |
| `test_cloudmail.py` | 158 | `UP031` | Use format specifiers instead of percent format |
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
| `test_letters.py` | 321 | `UP017` | Use `datetime.UTC` alias |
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
| `test_replies.py` | 776 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 781 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 783 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 790 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 792 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 798 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 801 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 803 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 809 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 811 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 816 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 892 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 895 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 897 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 899 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 901 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 903 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 906 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 908 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 910 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_replies.py` | 919 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_reply_only.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_repository.py` | 15 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_requests.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_safekeeping.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_safekeeping.py` | 29 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_safekeeping.py` | 106 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_safekeeping.py` | 158 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_safekeeping.py` | 161 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 48 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 96 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 96 | `B023` | Function definition does not bind loop variable `answers` |
| `test_sending.py` | 97 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 119 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 119 | `B023` | Function definition does not bind loop variable `answers` |
| `test_sending.py` | 120 | `B023` | Function definition does not bind loop variable `asked` |
| `test_sending.py` | 265 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 288 | `I001` | Import block is un-sorted or un-formatted |
| `test_sending.py` | 302 | `UP012` | Unnecessary call to `encode` as UTF-8 |
| `test_sending.py` | 306 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_sending.py` | 325 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `test_simplelogin.py` | 3 | `I001` | Import block is un-sorted or un-formatted |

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
| `acp_mcp.py` | 39 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 49 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 90 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 109 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `acp_mcp.py` | 133 | `PYI034` | `__enter__` methods in classes like `Remote` usually return `self` at runtime |
| `acp_mcp.py` | 136 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `acp_mcp.py` | 269 | `UP041` | Replace aliased errors with `TimeoutError` |
| `acp_mcp.py` | 290 | `BLE001` | Do not catch blind exception: `Exception` |
| `acp_mcp.py` | 323 | `BLE001` | Do not catch blind exception: `Exception` |
| `acp_mcp.py` | 332 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 117 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `cli.py` | 346 | `UP031` | Use format specifiers instead of percent format |
| `cli.py` | 758 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 1033 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `cli.py` | 1153 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `connections.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `connections.py` | 351 | `BLE001` | Do not catch blind exception: `Exception` |
| `control.py` | 20 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `control.py` | 278 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `control.py` | 1073 | `I001` | Import block is un-sorted or un-formatted |
| `copilot_bridge.py` | 6 | `I001` | Import block is un-sorted or un-formatted |
| `copilot_bridge.py` | 13 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `copilot_bridge.py` | 288 | `I001` | Import block is un-sorted or un-formatted |
| `copilot_bridge.py` | 323 | `BLE001` | Do not catch blind exception: `Exception` |
| `export.py` | 15 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `export.py` | 49 | `PIE808` | Unnecessary `start` argument in `range` |
| `export.py` | 271 | `PIE810` | Call `startswith` once with a `tuple` |
| `gitflow.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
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
| `mcp.py` | 237 | `PYI034` | `__enter__` methods in classes like `Client` usually return `self` at runtime |
| `mcp.py` | 237 | `UP037` | Remove quotes from type annotation |
| `mcp.py` | 249 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `mcp.py` | 391 | `UP041` | Replace aliased errors with `TimeoutError` |
| `mcp.py` | 477 | `PYI034` | `__enter__` methods in classes like `PersistentClient` usually return `self` at runtime |
| `mcp.py` | 477 | `UP037` | Remove quotes from type annotation |
| `mcp.py` | 481 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `modelicons.py` | 68 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `modelmetadata.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `agent.py` | 46 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterator` |
| `agent.py` | 54 | `I001` | Import block is un-sorted or un-formatted |
| `agent.py` | 63 | `I001` | Import block is un-sorted or un-formatted |
| `agent.py` | 63 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 64 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 65 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 66 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 67 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 68 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 69 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `agent.py` | 380 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 575 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 577 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 589 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 647 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 647 | `FURB167` | Use of regular expression alias `re.S` |
| `agent.py` | 795 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 810 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 826 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 834 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 916 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `agent.py` | 1353 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `agent.py` | 1596 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `agent.py` | 1608 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `agent.py` | 1855 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1878 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1893 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 1908 | `FURB167` | Use of regular expression alias `re.I` |
| `agent.py` | 2017 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `auth.py` | 28 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterator` |
| `calltrace.py` | 33 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `calltrace.py` | 135 | `SIM115` | Use a context manager for opening files |
| `compaction.py` | 63 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `compaction.py` | 80 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `compaction.py` | 254 | `FURB167` | Use of regular expression alias `re.I` |
| `compaction.py` | 261 | `FURB167` | Use of regular expression alias `re.I` |
| `copilot.py` | 14 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `imagefiles.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `imagefiles.py` | 11 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `imagefiles.py` | 74 | `SIM115` | Use a context manager for opening files |
| `progress.py` | 5 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `providers.py` | 41 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterator` |
| `providers.py` | 44 | `I001` | Import block is un-sorted or un-formatted |
| `providers.py` | 47 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `providers.py` | 48 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `providers.py` | 49 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `providers.py` | 94 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `providers.py` | 540 | `PYI034` | `__enter__` methods in classes like `_SocketTracker` usually return `self` at runtime |
| `providers.py` | 546 | `PYI036` | Star-args in `__exit__` should be annotated with `object` |
| `providers.py` | 613 | `PYI034` | `__enter__` methods in classes like `_StallWatch` usually return `self` at runtime |
| `providers.py` | 616 | `PYI036` | The first argument in `__exit__` should be annotated with `object` or `type[BaseException] \| None` |
| `providers.py` | 616 | `PYI036` | The second argument in `__exit__` should be annotated with `object` or `BaseException \| None` |
| `providers.py` | 616 | `PYI036` | The third argument in `__exit__` should be annotated with `object` or `types.TracebackType \| None` |
| `providers.py` | 699 | `SIM117` | Use a single `with` statement with multiple contexts instead of nested `with` statements |
| `providers.py` | 725 | `FURB167` | Use of regular expression alias `re.I` |
| `providers.py` | 1559 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `wsclient.py` | 16 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `wsclient.py` | 63 | `UP012` | Unnecessary UTF-8 `encoding` argument to `encode` |
| `server.py` | 15 | `I001` | Import block is un-sorted or un-formatted |
| `server.py` | 227 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `server.py` | 523 | `BLE001` | Do not catch blind exception: `Exception` |
| `server.py` | 631 | `BLE001` | Do not catch blind exception: `Exception` |
| `server.py` | 695 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `session.py` | 17 | `UP035` | Import from `collections.abc` instead: `Iterator` |
| `session.py` | 214 | `FURB188` | Prefer `str.removesuffix()` over conditionally replacing with slice. |
| `session.py` | 840 | `FURB167` | Use of regular expression alias `re.I` |
| `session.py` | 855 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `session.py` | 945 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 160 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 204 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 217 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 367 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `snapshots.py` | 390 | `PLW1510` | `subprocess.run` without explicit `check` argument |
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
| `workbench.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `workbench.py` | 79 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `workbench.py` | 106 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `workbench.py` | 444 | `I001` | Import block is un-sorted or un-formatted |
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
| `test_aimlapi.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_anthropic_images.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_auth.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_azure.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_bedrock.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_brand_assets.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_browser_driver.py` | 2 | `I001` | Import block is un-sorted or un-formatted |

_371 more issues not shown in Markdown; see the JSON report._

### walidboulanouar/freefall

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `bench_pointer.py` | 25 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 27 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 115 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `frame_guard.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `frame_guard.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 22 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 227 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_report.py` | 236 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 246 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 253 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 259 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 263 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 195 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 237 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 421 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 546 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 549 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 604 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 650 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 732 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `bench_speed.py` | 777 | `SIM201` | Use `args.endpoint != "vad"` instead of `not args.endpoint == "vad"` |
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
| `executor.py` | 65 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 145 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `executor.py` | 145 | `BLE001` | Do not catch blind exception: `Exception` |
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
| `early.py` | 64 | `BLE001` | Do not catch blind exception: `Exception` |
| `early.py` | 176 | `BLE001` | Do not catch blind exception: `Exception` |
| `local_speech.py` | 28 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterable` |
| `sources.py` | 11 | `UP035` | Import from `collections.abc` instead: `AsyncIterator` |
| `voice.py` | 17 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Awaitable`, `Callable` |
| `voice.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 132 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 224 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 236 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 238 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 310 | `SIM113` | Use `enumerate()` for index variable `seq` in `for` loop |
| `bench_live.py` | 669 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 688 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `__init__.py` | 6 | `RUF022` | `__all__` is not sorted |
| `loop.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `loop.py` | 18 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `loop.py` | 57 | `FURB167` | Use of regular expression alias `re.I` |
| `loop.py` | 529 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 542 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 563 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 904 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 904 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 911 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 911 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 1552 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1560 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1635 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `loop.py` | 1823 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1823 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2225 | `RUF059` | Unpacked variable `stopped` is never used |
| `loop.py` | 2226 | `BLE001` | Do not catch blind exception: `Exception` |
| `prompt.py` | 16 | `FURB167` | Use of regular expression alias `re.I` |
| `prompt.py` | 364 | `PERF402` | Use `list` or `list.copy` to create a copy of a list |
| `backends.py` | 153 | `BLE001` | Do not catch blind exception: `Exception` |
| `backends.py` | 158 | `BLE001` | Do not catch blind exception: `Exception` |
| `capturer.py` | 7 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `capturer.py` | 89 | `BLE001` | Do not catch blind exception: `Exception` |
| `capturer.py` | 99 | `UP037` | Remove quotes from type annotation |
| `displays.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `N813`) |
| `catalog.py` | 26 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `catalog.py` | 66 | `UP017` | Use `datetime.UTC` alias |
| `catalog.py` | 212 | `SIM115` | Use a context manager for opening files |
| `cli.py` | 116 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 130 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 149 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 160 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 200 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 222 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 253 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 307 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `cli.py` | 626 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 760 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 884 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 948 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 1013 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1077 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1124 | `PERF402` | Use `list` or `list.copy` to create a copy of a list |
| `cli.py` | 1180 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1193 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `cli.py` | 1397 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1408 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 118 | `FURB167` | Use of regular expression alias `re.S` |
| `commands.py` | 143 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `commands.py` | 176 | `UP037` | Remove quotes from type annotation |
| `commands.py` | 180 | `UP037` | Remove quotes from type annotation |
| `commands.py` | 188 | `UP037` | Remove quotes from type annotation |
| `commands.py` | 220 | `UP007` | Use `X \| Y` for type annotations |
| `commands.py` | 367 | `PIE810` | Call `startswith` once with a `tuple` |
| `commands.py` | 403 | `FURB167` | Use of regular expression alias `re.S` |
| `config.py` | 384 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `__init__.py` | 23 | `RUF022` | `__all__` is not sorted |
| `base.py` | 17 | `UP035` | Import from `collections.abc` instead: `Sequence` |
| `base.py` | 21 | `RUF022` | `__all__` is not sorted |
| `fake.py` | 6 | `UP035` | Import from `collections.abc` instead: `Sequence` |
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
| `elements.py` | 164 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `instant.py` | 29 | `I001` | Import block is un-sorted or un-formatted |
| `instant.py` | 51 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 53 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 55 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 58 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 61 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 68 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 70 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 71 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 72 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 73 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 74 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 93 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 157 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 211 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 214 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `instant.py` | 224 | `FURB167` | Use of regular expression alias `re.S` |
| `instant.py` | 255 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 256 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 257 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 317 | `FURB167` | Use of regular expression alias `re.I` |
| `instant.py` | 318 | `FURB167` | Use of regular expression alias `re.I` |
| `__init__.py` | 13 | `RUF022` | `__all__` is not sorted |
| `agent.py` | 376 | `S112` | `try`-`except`-`continue` detected, consider logging the exception |
| `agent.py` | 376 | `BLE001` | Do not catch blind exception: `Exception` |
| `agent.py` | 409 | `BLE001` | Do not catch blind exception: `Exception` |
| `agent.py` | 503 | `BLE001` | Do not catch blind exception: `Exception` |
| `agent.py` | 522 | `BLE001` | Do not catch blind exception: `Exception` |
| `base.py` | 12 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Sequence` |
| `base.py` | 19 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 20 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 25 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 26 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `base.py` | 42 | `UP037` | Remove quotes from type annotation |
| `fake.py` | 17 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Sequence` |
| `gemini.py` | 13 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Sequence` |
| `openai.py` | 16 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Sequence` |
| `openai.py` | 236 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `openai.py` | 236 | `BLE001` | Do not catch blind exception: `Exception` |
| `resolve.py` | 19 | `UP035` | Import from `collections.abc` instead: `Awaitable`, `Callable` |
| `resolve.py` | 308 | `BLE001` | Do not catch blind exception: `Exception` |
| `resolve.py` | 363 | `BLE001` | Do not catch blind exception: `Exception` |
| `__init__.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `open_links.py` | 10 | `FURB167` | Use of regular expression alias `re.I` |
| `__init__.py` | 13 | `I001` | Import block is un-sorted or un-formatted |
| `__init__.py` | 21 | `RUF022` | `__all__` is not sorted |
| `dexter.py` | 127 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `dexter.py` | 127 | `BLE001` | Do not catch blind exception: `Exception` |
| `dexter.py` | 274 | `BLE001` | Do not catch blind exception: `Exception` |

_666 more issues not shown in Markdown; see the JSON report._

