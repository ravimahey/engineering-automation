# Trending Python Repos: Lint Report (2026-12-28)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [21ar/open-ui](https://github.com/21ar/open-ui) | 15 | `I001` (7), `F401` (2), `C408` (2) | 4 |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 558 | `UP031` (367), `RUF059` (34), `RUF100` (29) | 35 |
| [Bndrwe/bob](https://github.com/Bndrwe/bob) | 1021 | `UP031` (471), `PLW1510` (145), `I001` (115) | 136 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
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

### Bndrwe/bob

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `blender_bench.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `blender_bench.py` | 333 | `RUF059` | Unpacked variable `w` is never used |
| `blender_bench.py` | 333 | `RUF059` | Unpacked variable `rc` is never used |
| `blender_bench.py` | 338 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 340 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 438 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 439 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 440 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 451 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 452 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 465 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 468 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 481 | `UP031` | Use format specifiers instead of percent format |
| `blender_bench.py` | 497 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 501 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `blender_bench.py` | 501 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 505 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 508 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `blender_bench.py` | 508 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 510 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 514 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 516 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 527 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 539 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 549 | `RUF059` | Unpacked variable `r` is never used |
| `blender_bench.py` | 579 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 586 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 740 | `B023` | Function definition does not bind loop variable `c` |
| `blender_bench.py` | 745 | `B023` | Function definition does not bind loop variable `c` |
| `blender_bench.py` | 749 | `B023` | Function definition does not bind loop variable `r` |
| `blender_bench.py` | 749 | `B023` | Function definition does not bind loop variable `r` |
| `blender_bench.py` | 769 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 782 | `RUF059` | Unpacked variable `r` is never used |
| `blender_bench.py` | 782 | `RUF059` | Unpacked variable `rc` is never used |
| `blender_bench.py` | 830 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 835 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 844 | `C401` | Unnecessary generator (rewrite as a set comprehension) |
| `blender_bench.py` | 860 | `SIM115` | Use a context manager for opening files |
| `blender_bench.py` | 902 | `SIM115` | Use a context manager for opening files |
| `check_glb.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `check_glb.py` | 11 | `I001` | Import block is un-sorted or un-formatted |
| `check_glb.py` | 38 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 43 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 54 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 74 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 85 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 91 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 101 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 105 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 107 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 113 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 118 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 125 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 129 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 134 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 138 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 151 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 155 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 163 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 168 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 172 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 177 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 179 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 182 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 186 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 189 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 193 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 198 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 205 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 211 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 214 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 217 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 221 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 226 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 230 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 235 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 238 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 243 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 245 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 247 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 253 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 257 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 260 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 264 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 266 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 268 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 277 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 281 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 284 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 286 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 291 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 292 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 292 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 298 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 301 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 303 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `check_glb.py` | 307 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 313 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 317 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 321 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 331 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 335 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 343 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 346 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 350 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 352 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 355 | `PLC0206` | Extracting value from dictionary without calling `.items()` |
| `check_glb.py` | 361 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 367 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 371 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 373 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 374 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 387 | `UP031` | Use format specifiers instead of percent format |
| `compare.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `compare.py` | 5 | `I001` | Import block is un-sorted or un-formatted |
| `compare.py` | 33 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `compare.py` | 40 | `BLE001` | Do not catch blind exception: `Exception` |
| `compat.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `compat.py` | 17 | `I001` | Import block is un-sorted or un-formatted |
| `compat.py` | 27 | `FURB167` | Use of regular expression alias `re.M` |
| `compat.py` | 29 | `FURB167` | Use of regular expression alias `re.M` |
| `compat.py` | 37 | `FURB167` | Use of regular expression alias `re.S` |
| `compat.py` | 44 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `compat.py` | 44 | `BLE001` | Do not catch blind exception: `Exception` |
| `compat.py` | 49 | `FURB167` | Use of regular expression alias `re.S` |
| `compat.py` | 55 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `compat.py` | 55 | `BLE001` | Do not catch blind exception: `Exception` |
| `compat.py` | 76 | `SIM115` | Use a context manager for opening files |
| `compat.py` | 77 | `PIE810` | Call `endswith` once with a `tuple` |
| `compat.py` | 78 | `SIM115` | Use a context manager for opening files |
| `compat.py` | 78 | `FURB167` | Use of regular expression alias `re.S` |
| `compat.py` | 81 | `SIM115` | Use a context manager for opening files |
| `compat.py` | 84 | `SIM115` | Use a context manager for opening files |
| `compat.py` | 103 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `compat.py` | 107 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `compat.py` | 113 | `UP031` | Use format specifiers instead of percent format |
| `compat.py` | 114 | `BLE001` | Do not catch blind exception: `Exception` |
| `fbx_blender.py` | 5 | `I001` | Import block is un-sorted or un-formatted |
| `figures.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `figures.py` | 75 | `RUF034` | Useless `if`-`else` condition |
| `fuzz.py` | 25 | `I001` | Import block is un-sorted or un-formatted |
| `fuzz.py` | 72 | `UP031` | Use format specifiers instead of percent format |
| `fuzz.py` | 89 | `RUF046` | Value being cast to `int` is already an integer |
| `fuzz.py` | 346 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 351 | `UP031` | Use format specifiers instead of percent format |
| `fuzz.py` | 440 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `fuzz.py` | 478 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `fuzz.py` | 481 | `B023` | Function definition does not bind loop variable `sfx` |
| `fuzz.py` | 486 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `fuzz.py` | 489 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `fuzz.py` | 501 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `fuzz.py` | 707 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 726 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 754 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 775 | `PLR1736` | List index lookup in `enumerate()` loop |
| `fuzz.py` | 785 | `PLR1736` | List index lookup in `enumerate()` loop |
| `fuzz.py` | 804 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 821 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 846 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 884 | `FURB167` | Use of regular expression alias `re.M` |
| `fuzz.py` | 902 | `FURB167` | Use of regular expression alias `re.M` |
| `fuzz.py` | 1053 | `FURB192` | Prefer `min` over `sorted()` to compute the minimum value in a sequence |
| `fuzz.py` | 1061 | `FURB192` | Prefer `min` over `sorted()` to compute the minimum value in a sequence |
| `time_blender.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `time_blender.py` | 7 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `time_gear_blank.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `time_gear_blank.py` | 5 | `I001` | Import block is un-sorted or un-formatted |
| `time_gear_blank.py` | 6 | `F401` | `mathutils.Vector` imported but unused |
| `time_pegboard.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `time_pegboard.py` | 5 | `I001` | Import block is un-sorted or un-formatted |
| `time_pegboard.py` | 5 | `F401` | `math` imported but unused |
| `time_pegboard.py` | 6 | `F401` | `mathutils.Vector` imported but unused |
| `time_pipe.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `time_pipe.py` | 1 | `F401` | `sys` imported but unused |
| `time_pipe.py` | 8 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `time_pipe_tee.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `time_pipe_tee.py` | 5 | `I001` | Import block is un-sorted or un-formatted |
| `time_pipe_tee.py` | 6 | `F401` | `mathutils.Vector` imported but unused |
| `summary_card.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `summary_card.py` | 4 | `I001` | Import block is un-sorted or un-formatted |
| `summary_card.py` | 4 | `F401` | `textwrap` imported but unused |
| `summary_card.py` | 8 | `I001` | Import block is un-sorted or un-formatted |
| `test_3mf.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `test_3mf.py` | 17 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_3mf.py` | 223 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_anim.py` | 11 | `F401` | `test_rig.IDENT` imported but unused |
| `test_anim.py` | 11 | `F401` | `test_rig.mul` imported but unused |
| `test_anim.py` | 16 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 60 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 61 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 69 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 70 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 71 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 86 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 97 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `test_anim.py` | 170 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 170 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 181 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `test_anim.py` | 192 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 196 | `UP031` | Use format specifiers instead of percent format |

_821 more issues not shown in Markdown; see the JSON report._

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

