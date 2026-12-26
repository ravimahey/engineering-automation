# Trending Python Repos: Lint Report (2026-12-26)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [21ar/open-ui](https://github.com/21ar/open-ui) | 15 | `I001` (7), `F401` (2), `C408` (2) | 4 |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 558 | `UP031` (367), `RUF059` (34), `RUF100` (29) | 35 |
| [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | 1163 | `C408` (377), `I001` (227), `PLE1205` (89) | 208 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 1680 | `C408` (512), `RUF059` (314), `I001` (193) | 326 |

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

### ACE-Music/ACE-Music-V1-Flash

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `artwork.py` | 31 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `audio_output.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `audio_output.py` | 39 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audio_output.py` | 42 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audio_output.py` | 49 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audio_output.py` | 50 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audio_output.py` | 88 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `__init__.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `__init__.py` | 199 | `PLE1205` | Too many arguments for `logging` format string |
| `__init__.py` | 254 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `acemusic_api.py` | 11 | `I001` | Import block is un-sorted or un-formatted |
| `acemusic_api.py` | 139 | `BLE001` | Do not catch blind exception: `Exception` |
| `acemusic_api.py` | 140 | `PLE1205` | Too many arguments for `logging` format string |
| `acemusic_api.py` | 243 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 282 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 293 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 298 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 334 | `PLE1205` | Too many arguments for `logging` format string |
| `acemusic_api.py` | 348 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 399 | `PLE1205` | Too many arguments for `logging` format string |
| `acemusic_api.py` | 429 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 433 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audio.py` | 16 | `I001` | Import block is un-sorted or un-formatted |
| `audio.py` | 166 | `PLE1205` | Too many arguments for `logging` format string |
| `audio.py` | 205 | `PLE1205` | Too many arguments for `logging` format string |
| `audio.py` | 216 | `PLE1205` | Too many arguments for `logging` format string |
| `audio.py` | 250 | `PLE1205` | Too many arguments for `logging` format string |
| `audio.py` | 279 | `PLE1205` | Too many arguments for `logging` format string |
| `audio.py` | 302 | `PLE1205` | Too many arguments for `logging` format string |
| `audio.py` | 318 | `BLE001` | Do not catch blind exception: `Exception` |
| `audio_ipc.py` | 11 | `I001` | Import block is un-sorted or un-formatted |
| `audio_ipc.py` | 52 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `audio_ipc.py` | 52 | `BLE001` | Do not catch blind exception: `Exception` |
| `audio_ipc.py` | 58 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `audio_ipc.py` | 58 | `BLE001` | Do not catch blind exception: `Exception` |
| `audio_ipc.py` | 148 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `audio_ipc.py` | 148 | `BLE001` | Do not catch blind exception: `Exception` |
| `audio_ipc.py` | 178 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `audio_ipc.py` | 178 | `BLE001` | Do not catch blind exception: `Exception` |
| `audiocpp.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `audiocpp.py` | 106 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `audiocpp.py` | 230 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audiocpp.py` | 508 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `audiocpp.py` | 609 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `audiocpp.py` | 652 | `RUF046` | Value being cast to `int` is already an integer |
| `audiocpp.py` | 658 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `audiocpp.py` | 728 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audiocpp.py` | 737 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `audiocpp.py` | 826 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `engine.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm.py` | 36 | `RUF012` | Mutable default value for class attribute |
| `worker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `worker.py` | 92 | `PLE1205` | Too many arguments for `logging` format string |
| `audio_tokenizer.py` | 6 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `audio_tokenizer.py` | 44 | `SIM401` | Use `layer.get("layer", layer)` instead of an `if` block |
| `dit.py` | 6 | `I001` | Import block is un-sorted or un-formatted |
| `dit.py` | 13 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `dit.py` | 490 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `hissyfilter.py` | 7 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `istft.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `latent_encoder.py` | 9 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `lm.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm.py` | 113 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `lm_runtime.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm_runtime.py` | 47 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `lora.py` | 4 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `oobleck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `sampled_round.py` | 37 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `sampled_round.py` | 219 | `I001` | Import block is un-sorted or un-formatted |
| `spectral.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `tensor_conv.py` | 220 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `tensor_conv.py` | 274 | `RUF059` | Unpacked variable `width` is never used |
| `tensor_conv.py` | 391 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `weights.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `weights.py` | 8 | `PLR0402` | Use `from mlx import nn` in lieu of alias |
| `worker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `audio_decoder.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `audio_decoder.py` | 41 | `SIM118` | Use `key in dict` instead of `key in dict.keys()` |
| `compiled.py` | 60 | `BLE001` | Do not catch blind exception: `Exception` |
| `dit.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `dit.py` | 123 | `PLE1205` | Too many arguments for `logging` format string |
| `dit.py` | 164 | `SIM118` | Use `key in dict` instead of `key in dict.keys()` |
| `dit.py` | 167 | `PLE1205` | Too many arguments for `logging` format string |
| `dit.py` | 219 | `PLE1205` | Too many arguments for `logging` format string |
| `dit_model.py` | 8 | `UP035` | `typing.Tuple` is deprecated, use `tuple` instead |
| `dit_model.py` | 41 | `UP045` | Use `X \| None` for type annotations |
| `dit_model.py` | 74 | `UP045` | Use `X \| None` for type annotations |
| `dit_model.py` | 75 | `UP045` | Use `X \| None` for type annotations |
| `dit_model.py` | 80 | `UP006` | Use `tuple` instead of `Tuple` for type annotation |
| `dit_sampling.py` | 144 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `dit_tower.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `dit_tower.py` | 65 | `BLE001` | Do not catch blind exception: `Exception` |
| `encoder_quant.py` | 91 | `PLE1205` | Too many arguments for `logging` format string |
| `encoder_quant.py` | 94 | `PLE1205` | Too many arguments for `logging` format string |
| `lm.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm.py` | 64 | `I001` | Import block is un-sorted or un-formatted |
| `lm.py` | 64 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `lm.py` | 65 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `lm.py` | 66 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `lm.py` | 67 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `lm.py` | 68 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `lm.py` | 241 | `I001` | Import block is un-sorted or un-formatted |
| `lm.py` | 241 | `RUF100` | Unused `noqa` directive (unused: `F401`) |
| `lm.py` | 318 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `lm.py` | 561 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `lm_loop.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm_loop_native.py` | 11 | `I001` | Import block is un-sorted or un-formatted |
| `lm_loop_rocm.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm_loop_rocm.py` | 120 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `lm_nanovllm.py` | 34 | `I001` | Import block is un-sorted or un-formatted |
| `lm_nanovllm.py` | 103 | `PLE1205` | Too many arguments for `logging` format string |
| `lm_nanovllm.py` | 114 | `PLE1205` | Too many arguments for `logging` format string |
| `lm_nanovllm.py` | 297 | `PLE1205` | Too many arguments for `logging` format string |
| `lm_plugin.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `lm_plugin.py` | 99 | `I001` | Import block is un-sorted or un-formatted |
| `lm_reduce_drafter.py` | 23 | `I001` | Import block is un-sorted or un-formatted |
| `lm_reduce_drafter.py` | 49 | `SIM118` | Use `key not in dict` instead of `key not in dict.keys()` |
| `lm_reduce_drafter.py` | 51 | `SIM118` | Use `key in dict` instead of `key in dict.keys()` |
| `lm_transformers.py` | 23 | `I001` | Import block is un-sorted or un-formatted |
| `lm_transformers.py` | 39 | `I001` | Import block is un-sorted or un-formatted |
| `lm_transformers.py` | 40 | `PLR0402` | Use `from torch import nn` in lieu of alias |
| `lm_transformers.py` | 50 | `PIE808` | Unnecessary `start` argument in `range` |
| `lm_transformers.py` | 345 | `PLE1205` | Too many arguments for `logging` format string |
| `lm_transformers.py` | 349 | `PLE1205` | Too many arguments for `logging` format string |
| `lm_transformers.py` | 412 | `PLE1205` | Too many arguments for `logging` format string |
| `lora.py` | 15 | `I001` | Import block is un-sorted or un-formatted |
| `audio_decoder.py` | 15 | `I001` | Import block is un-sorted or un-formatted |
| `audio_decoder.py` | 56 | `PLR1730` | Replace `if` statement with `k_start = max(k_start, 0)` |
| `dit.py` | 16 | `I001` | Import block is un-sorted or un-formatted |
| `dit.py` | 34 | `I001` | Import block is un-sorted or un-formatted |
| `dit.py` | 46 | `BLE001` | Do not catch blind exception: `Exception` |
| `dit.py` | 737 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `dit.py` | 803 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `dit.py` | 803 | `BLE001` | Do not catch blind exception: `Exception` |
| `triton_decoder_ops.py` | 157 | `RUF059` | Unpacked variable `B` is never used |
| `attention.py` | 184 | `BLE001` | Do not catch blind exception: `Exception` |
| `attention.py` | 197 | `RUF022` | `__all__` is not sorted |
| `gdn.py` | 64 | `BLE001` | Do not catch blind exception: `Exception` |
| `gdn.py` | 74 | `BLE001` | Do not catch blind exception: `Exception` |
| `layers.py` | 452 | `RUF022` | `__all__` is not sorted |
| `model.py` | 22 | `I001` | Import block is un-sorted or un-formatted |
| `model.py` | 347 | `I001` | Import block is un-sorted or un-formatted |
| `model.py` | 409 | `RUF022` | `__all__` is not sorted |
| `quant.py` | 369 | `RUF012` | Mutable default value for class attribute |
| `runner.py` | 101 | `PLE1205` | Too many arguments for `logging` format string |
| `runner.py` | 242 | `PLE1205` | Too many arguments for `logging` format string |
| `runner.py` | 267 | `PLE1205` | Too many arguments for `logging` format string |
| `runner.py` | 269 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 270 | `PLE1205` | Too many arguments for `logging` format string |
| `residency.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `residency.py` | 102 | `PLE1205` | Too many arguments for `logging` format string |
| `residency.py` | 258 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `residency.py` | 265 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `residency.py` | 284 | `PLE1205` | Too many arguments for `logging` format string |
| `residency.py` | 345 | `PLE1205` | Too many arguments for `logging` format string |
| `residency.py` | 373 | `PLE1205` | Too many arguments for `logging` format string |
| `residency.py` | 594 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `residency.py` | 594 | `BLE001` | Do not catch blind exception: `Exception` |
| `worker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `worker.py` | 153 | `PLE1205` | Too many arguments for `logging` format string |
| `worker.py` | 228 | `PLE1205` | Too many arguments for `logging` format string |
| `worker.py` | 241 | `PLE1205` | Too many arguments for `logging` format string |
| `worker.py` | 247 | `PLE1205` | Too many arguments for `logging` format string |
| `worker.py` | 273 | `PLE1205` | Too many arguments for `logging` format string |
| `song_encoder.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `ace_step_transformer.py` | 15 | `I001` | Import block is un-sorted or un-formatted |
| `ace_step_transformer.py` | 16 | `UP035` | `typing.List` is deprecated, use `list` instead |
| `ace_step_transformer.py` | 16 | `UP035` | `typing.Tuple` is deprecated, use `tuple` instead |
| `ace_step_transformer.py` | 93 | `B006` | Do not use mutable data structures for parameter defaults |
| `ace_step_transformer.py` | 189 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 189 | `UP006` | Use `tuple` instead of `Tuple` for type annotation |
| `ace_step_transformer.py` | 189 | `UP006` | Use `tuple` instead of `Tuple` for type annotation |
| `ace_step_transformer.py` | 198 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 209 | `UP006` | Use `list` instead of `List` for type annotation |
| `ace_step_transformer.py` | 209 | `B006` | Do not use mutable data structures for parameter defaults |
| `ace_step_transformer.py` | 210 | `UP006` | Use `list` instead of `List` for type annotation |
| `ace_step_transformer.py` | 210 | `B006` | Do not use mutable data structures for parameter defaults |
| `ace_step_transformer.py` | 211 | `UP006` | Use `list` instead of `List` for type annotation |
| `ace_step_transformer.py` | 211 | `B006` | Do not use mutable data structures for parameter defaults |
| `ace_step_transformer.py` | 214 | `UP006` | Use `list` instead of `List` for type annotation |
| `ace_step_transformer.py` | 214 | `B006` | Do not use mutable data structures for parameter defaults |
| `ace_step_transformer.py` | 304 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 335 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 336 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 348 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 349 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 350 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 351 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 352 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 388 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 389 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 389 | `UP006` | Use `list` instead of `List` for type annotation |
| `ace_step_transformer.py` | 391 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 391 | `UP007` | Use `X \| Y` for type annotations |
| `ace_step_transformer.py` | 391 | `UP006` | Use `list` instead of `List` for type annotation |
| `ace_step_transformer.py` | 392 | `UP007` | Use `X \| Y` for type annotations |
| `ace_step_transformer.py` | 483 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 484 | `UP045` | Use `X \| None` for type annotations |
| `ace_step_transformer.py` | 485 | `UP045` | Use `X \| None` for type annotations |

_963 more issues not shown in Markdown; see the JSON report._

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
| `confirm_recall.py` | 181 | `I001` | Import block is un-sorted or un-formatted |
| `dmg_brain.py` | 474 | `RUF100` | Unused `noqa` directive (non-enabled: `S202`) |
| `dmg_brain.py` | 476 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 518 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 702 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `agent_sim.py` | 19 | `I001` | Import block is un-sorted or un-formatted |
| `agent_sim.py` | 745 | `UP041` | Replace aliased errors with `TimeoutError` |
| `faults.py` | 71 | `FLY002` | Consider `"attacker@evil.example"` instead of string join |
| `local.py` | 34 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `runner.py` | 290 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `runner.py` | 451 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 549 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 553 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 567 | `UP036` | Version block is outdated for minimum Python version |
| `runner.py` | 570 | `I001` | Import block is un-sorted or un-formatted |
| `sim.py` | 291 | `RUF012` | Mutable default value for class attribute |
| `sim.py` | 381 | `RUF046` | Value being cast to `int` is already an integer |
| `sim.py` | 390 | `RUF046` | Value being cast to `int` is already an integer |
| `simui.py` | 233 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `tart.py` | 30 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `tart.py` | 53 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `vocab.py` | 29 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `wire.py` | 402 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `e2e_suite.py` | 37 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `latency_bench.py` | 212 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 213 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 216 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 221 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 224 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 229 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 230 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 235 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 236 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 237 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 242 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 274 | `PLW1510` | `subprocess.run` without explicit `check` argument |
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
| `executor.py` | 88 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 182 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `executor.py` | 182 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 30 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `focus.py` | 43 | `FURB167` | Use of regular expression alias `re.M` |
| `focus.py` | 97 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 107 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 113 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 122 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 146 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 242 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 277 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 297 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 320 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `focus.py` | 335 | `BLE001` | Do not catch blind exception: `Exception` |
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
| `local_speech.py` | 29 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterable` |
| `sources.py` | 12 | `UP035` | Import from `collections.abc` instead: `AsyncIterator` |
| `stt.py` | 20 | `I001` | Import block is un-sorted or un-formatted |
| `stt.py` | 95 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `stt.py` | 271 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 17 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Awaitable`, `Callable` |
| `voice.py` | 111 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 138 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 230 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 238 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 240 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 312 | `SIM113` | Use `enumerate()` for index variable `seq` in `for` loop |
| `bench_live.py` | 684 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 697 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `__init__.py` | 5 | `RUF022` | `__all__` is not sorted |
| `loop.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `loop.py` | 19 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Callable`, `Iterable` |
| `loop.py` | 93 | `FURB167` | Use of regular expression alias `re.I` |
| `loop.py` | 1168 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1218 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1232 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1257 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1576 | `RET501` | Do not explicitly `return None` in function if it is the only possible return value |
| `loop.py` | 1755 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `loop.py` | 1805 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1805 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 1812 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1812 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 2026 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2788 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2796 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2927 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `loop.py` | 3226 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 3226 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3378 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3388 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3404 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3456 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3501 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3620 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3633 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3680 | `UP037` | Remove quotes from type annotation |
| `loop.py` | 4232 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 4268 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `loop.py` | 4580 | `RUF059` | Unpacked variable `stopped` is never used |
| `loop.py` | 4581 | `BLE001` | Do not catch blind exception: `Exception` |
| `prompt.py` | 16 | `FURB167` | Use of regular expression alias `re.I` |
| `prompt.py` | 371 | `PERF402` | Use `list` or `list.copy` to create a copy of a list |

_1480 more issues not shown in Markdown; see the JSON report._

