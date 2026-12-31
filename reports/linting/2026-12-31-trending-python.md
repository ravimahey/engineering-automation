# Trending Python Repos: Lint Report (2026-12-31)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [21ar/open-ui](https://github.com/21ar/open-ui) | 15 | `I001` (7), `F401` (2), `C408` (2) | 4 |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 558 | `UP031` (367), `RUF059` (34), `RUF100` (29) | 35 |
| [Bndrwe/bob](https://github.com/Bndrwe/bob) | 1065 | `UP031` (482), `PLW1510` (152), `I001` (121) | 143 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 3568 | `C408` (1136), `RUF059` (920), `I001` (352) | 520 |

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
| `blender_bench.py` | 341 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 447 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 459 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 460 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 477 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 484 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 497 | `UP031` | Use format specifiers instead of percent format |
| `blender_bench.py` | 512 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 513 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 529 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `blender_bench.py` | 529 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 538 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `blender_bench.py` | 538 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 580 | `RUF059` | Unpacked variable `r` is never used |
| `blender_bench.py` | 610 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `blender_bench.py` | 617 | `BLE001` | Do not catch blind exception: `Exception` |
| `blender_bench.py` | 771 | `B023` | Function definition does not bind loop variable `c` |
| `blender_bench.py` | 776 | `B023` | Function definition does not bind loop variable `c` |
| `blender_bench.py` | 780 | `B023` | Function definition does not bind loop variable `r` |
| `blender_bench.py` | 780 | `B023` | Function definition does not bind loop variable `r` |
| `blender_bench.py` | 814 | `RUF059` | Unpacked variable `r` is never used |
| `blender_bench.py` | 814 | `RUF059` | Unpacked variable `rc` is never used |
| `blender_bench.py` | 878 | `C401` | Unnecessary generator (rewrite as a set comprehension) |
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
| `check_glb.py` | 228 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 232 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 237 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 240 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 246 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 248 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 250 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 256 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 260 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 263 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 267 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 269 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 277 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 286 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 290 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 293 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 295 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 300 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 301 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 301 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 307 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 310 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 312 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `check_glb.py` | 316 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 322 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 326 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 330 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 340 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 344 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 352 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 355 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 359 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 361 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 364 | `PLC0206` | Extracting value from dictionary without calling `.items()` |
| `check_glb.py` | 370 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 376 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 380 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 382 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 383 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 387 | `UP031` | Use format specifiers instead of percent format |
| `check_glb.py` | 399 | `UP031` | Use format specifiers instead of percent format |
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
| `fuzz.py` | 487 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `fuzz.py` | 492 | `B023` | Function definition does not bind loop variable `sfx` |
| `fuzz.py` | 497 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `fuzz.py` | 500 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `fuzz.py` | 512 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `fuzz.py` | 718 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 737 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 765 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 786 | `PLR1736` | List index lookup in `enumerate()` loop |
| `fuzz.py` | 796 | `PLR1736` | List index lookup in `enumerate()` loop |
| `fuzz.py` | 815 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 832 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 857 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `fuzz.py` | 895 | `FURB167` | Use of regular expression alias `re.M` |
| `fuzz.py` | 913 | `FURB167` | Use of regular expression alias `re.M` |
| `fuzz.py` | 1076 | `FURB192` | Prefer `min` over `sorted()` to compute the minimum value in a sequence |
| `fuzz.py` | 1084 | `FURB192` | Prefer `min` over `sorted()` to compute the minimum value in a sequence |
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
| `test_anim.py` | 198 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 220 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 264 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 316 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 326 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 347 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 382 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 395 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 406 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 416 | `B023` | Function definition does not bind loop variable `k` |
| `test_anim.py` | 417 | `UP031` | Use format specifiers instead of percent format |
| `test_anim.py` | 431 | `UP031` | Use format specifiers instead of percent format |

_865 more issues not shown in Markdown; see the JSON report._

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
| `pr_quality.py` | 147 | `FURB167` | Use of regular expression alias `re.S` |
| `pr_quality.py` | 151 | `FURB167` | Use of regular expression alias `re.M` |
| `pr_quality.py` | 154 | `FURB167` | Use of regular expression alias `re.M` |
| `pr_quality.py` | 296 | `FURB167` | Use of regular expression alias `re.I` |
| `pr_quality.py` | 302 | `FURB167` | Use of regular expression alias `re.I` |
| `pr_quality.py` | 358 | `FURB167` | Use of regular expression alias `re.M` |
| `pr_quality.py` | 501 | `BLE001` | Do not catch blind exception: `Exception` |
| `pr_quality.py` | 553 | `UP017` | Use `datetime.UTC` alias |
| `pr_quality.py` | 560 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `pr_quality.py` | 574 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 575 | `UP017` | Use `datetime.UTC` alias |
| `pr_quality.py` | 588 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 599 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 614 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `pr_quality.py` | 953 | `UP017` | Use `datetime.UTC` alias |
| `bench_pointer.py` | 25 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 27 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_pointer.py` | 115 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `frame_guard.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `frame_guard.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `freefall-brain.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `bench_report.py` | 19 | `I001` | Import block is un-sorted or un-formatted |
| `bench_report.py` | 19 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_report.py` | 319 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_report.py` | 332 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_report.py` | 356 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_report.py` | 388 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 392 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 426 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 443 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 452 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 460 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 465 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 472 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 478 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 482 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_report.py` | 515 | `ISC004` | Unparenthesized implicit string concatenation in collection |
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
| `confirm_recall.py` | 197 | `I001` | Import block is un-sorted or un-formatted |
| `dmg_brain.py` | 474 | `RUF100` | Unused `noqa` directive (non-enabled: `S202`) |
| `dmg_brain.py` | 476 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 518 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 702 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `agent_sim.py` | 19 | `I001` | Import block is un-sorted or un-formatted |
| `agent_sim.py` | 746 | `UP041` | Replace aliased errors with `TimeoutError` |
| `faults.py` | 71 | `FLY002` | Consider `"attacker@evil.example"` instead of string join |
| `host.py` | 32 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `host.py` | 140 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `host.py` | 229 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `local.py` | 37 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `outcome.py` | 54 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 59 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 63 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 65 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 70 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 75 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 80 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 109 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 139 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 144 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `outcome.py` | 157 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 160 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 164 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 166 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 167 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 170 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 177 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 180 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 181 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 186 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 379 | `FURB167` | Use of regular expression alias `re.I` |
| `outcome.py` | 580 | `FLY002` | Consider `f"{answer}\n{error}\n{log}"` instead of string join |
| `outcome.py` | 682 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `real_words.py` | 26 | `I001` | Import block is un-sorted or un-formatted |
| `real_words.py` | 31 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `real_words.py` | 635 | `UP030` | Use implicit references for positional format fields |
| `real_words.py` | 642 | `UP030` | Use implicit references for positional format fields |
| `real_words.py` | 925 | `RUF100` | Unused `noqa` directive (non-enabled: `PLC0415`) |
| `real_words.py` | 1414 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `runner.py` | 376 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `runner.py` | 404 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `runner.py` | 594 | `FURB167` | Use of regular expression alias `re.I` |
| `runner.py` | 742 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 848 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 1071 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 1075 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 1089 | `UP036` | Version block is outdated for minimum Python version |
| `runner.py` | 1092 | `I001` | Import block is un-sorted or un-formatted |
| `runner.py` | 1207 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `sim.py` | 291 | `RUF012` | Mutable default value for class attribute |
| `sim.py` | 381 | `RUF046` | Value being cast to `int` is already an integer |
| `sim.py` | 390 | `RUF046` | Value being cast to `int` is already an integer |
| `simui.py` | 258 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `tart.py` | 32 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `tart.py` | 145 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `video.py` | 32 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `video.py` | 285 | `SIM115` | Use a context manager for opening files |
| `video.py` | 433 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `video.py` | 513 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `vocab.py` | 31 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `vocab.py` | 422 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `vocab.py` | 1051 | `FURB167` | Use of regular expression alias `re.I` |
| `vocab.py` | 1195 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `web_words.py` | 145 | `FURB167` | Use of regular expression alias `re.I` |
| `web_words.py` | 145 | `FURB167` | Use of regular expression alias `re.S` |
| `web_words.py` | 303 | `SIM103` | Return the negated condition directly |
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
| `planner_prompt_ab.py` | 148 | `SIM103` | Return the negated condition directly |
| `planner_prompt_ab.py` | 216 | `BLE001` | Do not catch blind exception: `Exception` |
| `planner_prompt_ab.py` | 330 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `planner_prompt_ab.py` | 339 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `planner_prompt_ab.py` | 339 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `planner_prompt_ab.py` | 428 | `PLC0206` | Extracting value from dictionary without calling `.items()` |
| `route_probe.py` | 58 | `BLE001` | Do not catch blind exception: `Exception` |
| `route_probe.py` | 86 | `BLE001` | Do not catch blind exception: `Exception` |
| `score_addressed.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `score_addressed.py` | 37 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `score_addressed.py` | 38 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `accounts.py` | 31 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `ax.py` | 33 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 60 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `ax.py` | 60 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 69 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 74 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 97 | `BLE001` | Do not catch blind exception: `Exception` |
| `ax.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 9 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `executor.py` | 123 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 224 | `BLE001` | Do not catch blind exception: `Exception` |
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
| `focus.py` | 405 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 440 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 460 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 483 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `focus.py` | 498 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 522 | `RUF046` | Value being cast to `int` is already an integer |
| `focus.py` | 522 | `RUF046` | Value being cast to `int` is already an integer |
| `focus.py` | 528 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 538 | `RUF046` | Value being cast to `int` is already an integer |
| `focus.py` | 538 | `RUF046` | Value being cast to `int` is already an integer |
| `focus.py` | 544 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 561 | `BLE001` | Do not catch blind exception: `Exception` |

_3368 more issues not shown in Markdown; see the JSON report._

