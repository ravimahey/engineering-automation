# Trending Python Repos: Lint Report (2026-12-25)

Static lint scan (ruff 0.17.7, `check --isolated`, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 550 | `UP031` (361), `RUF059` (34), `RUF100` (29) | 35 |
| [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | 1161 | `C408` (375), `I001` (227), `PLE1205` (89) | 208 |
| [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | 28 | `I001` (26), `F401` (2) | 13 |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 325 | `ISC004` (110), `C408` (64), `I001` (48) | 58 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 1337 | `C408` (402), `RUF059` (244), `I001` (159) | 278 |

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
| `acemusic_api.py` | 220 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 259 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 270 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 275 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 311 | `PLE1205` | Too many arguments for `logging` format string |
| `acemusic_api.py` | 325 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 376 | `PLE1205` | Too many arguments for `logging` format string |
| `acemusic_api.py` | 406 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `acemusic_api.py` | 410 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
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

_961 more issues not shown in Markdown; see the JSON report._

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

### gary23w/f-ck_data_brokers

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `build_batch_coverage.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `build_batch_coverage.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `fuck_data_brokers.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `batch.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `batch.py` | 38 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `batch.py` | 51 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `batch.py` | 57 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `batch.py` | 107 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 13 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 14 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 15 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 17 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 18 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 19 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 20 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 21 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 22 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 23 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 24 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 26 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 28 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 28 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 29 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 29 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 30 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 31 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 32 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 33 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 35 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 35 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 36 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 36 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 37 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 38 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 41 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 42 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 43 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 44 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 44 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 44 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 45 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 45 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 46 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 47 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 47 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 50 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 50 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `cli.py` | 50 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `clock.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `cloudmail.py` | 93 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `commands.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `commands.py` | 152 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 175 | `UP032` | Use f-string instead of `format` call |
| `commands.py` | 506 | `PLC3002` | Lambda expression called directly. Execute the expression inline instead. |
| `commands.py` | 835 | `SIM210` | Use `bool(...)` instead of `True if ... else False` |
| `coverage.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `coverage.py` | 13 | `SIM905` | Consider using a list literal instead of `str.split` |
| `coverage.py` | 15 | `SIM905` | Consider using a list literal instead of `str.split` |
| `coverage.py` | 16 | `SIM905` | Consider using a list literal instead of `str.split` |
| `coverage.py` | 140 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `formcheck.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `formcheck.py` | 343 | `FURB167` | Use of regular expression alias `re.I` |
| `formcheck.py` | 344 | `FURB167` | Use of regular expression alias `re.I` |
| `inbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `inbound.py` | 63 | `UP031` | Use format specifiers instead of percent format |
| `inbound.py` | 63 | `SIM905` | Consider using a list literal instead of `str.split` |
| `inbound.py` | 130 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `inbound.py` | 226 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 277 | `FURB167` | Use of regular expression alias `re.M` |
| `inbound.py` | 330 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 419 | `BLE001` | Do not catch blind exception: `Exception` |
| `inbound.py` | 463 | `S112` | `try`-`except`-`continue` detected, consider logging the exception |
| `inbound.py` | 463 | `BLE001` | Do not catch blind exception: `Exception` |
| `intro.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `intro.py` | 130 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 157 | `UP031` | Use format specifiers instead of percent format |
| `intro.py` | 162 | `UP031` | Use format specifiers instead of percent format |
| `laws.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `laws.py` | 327 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `laws.py` | 367 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `laws.py` | 394 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mailsettings.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `mcp_server.py` | 15 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 27 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 30 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 34 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 44 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 53 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 56 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 58 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `mcp_server.py` | 277 | `BLE001` | Do not catch blind exception: `Exception` |
| `mcp_server.py` | 290 | `BLE001` | Do not catch blind exception: `Exception` |
| `menu.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `menu.py` | 57 | `B023` | Function definition does not bind loop variable `batch` |
| `menu.py` | 60 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 61 | `B023` | Function definition does not bind loop variable `number` |
| `menu.py` | 64 | `B023` | Function definition does not bind loop variable `number` |
| `optouts.py` | 12 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 15 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 20 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 23 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 30 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 33 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 36 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 39 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 44 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 46 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 49 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 53 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 57 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 60 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 66 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 68 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 73 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 75 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 83 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 93 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 102 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 107 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 111 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 115 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 123 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 133 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 140 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 150 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 155 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 166 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 169 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 172 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 175 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 180 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 183 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 186 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 189 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 198 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 201 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 204 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 207 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 212 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 217 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 220 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `optouts.py` | 256 | `FLY002` | Consider `f'{stop}\n\n{remove}\n\n{closing}'` instead of string join |
| `outbound.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `outbound.py` | 37 | `FURB167` | Use of regular expression alias `re.I` |
| `person.py` | 111 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `regions.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `registry.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `registry.py` | 202 | `BLE001` | Do not catch blind exception: `Exception` |
| `replies.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `replies.py` | 174 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 190 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 197 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 206 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 243 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 252 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 259 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 265 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 293 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 302 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 316 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 318 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 320 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 326 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 337 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `replies.py` | 650 | `SIM905` | Consider using a list literal instead of `str.split` |
| `replies.py` | 771 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 773 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 888 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 894 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 919 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 972 | `FURB167` | Use of regular expression alias `re.I` |
| `replies.py` | 1023 | `FURB167` | Use of regular expression alias `re.I` |
| `roster.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `roster.py` | 138 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `roster.py` | 138 | `BLE001` | Do not catch blind exception: `Exception` |
| `storage.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `storage.py` | 158 | `SIM115` | Use a context manager for opening files |
| `templates.py` | 43 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `templates.py` | 49 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `templates.py` | 51 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `templates.py` | 67 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `templates.py` | 85 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `templates.py` | 93 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `templates.py` | 102 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `tracker.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `tracker.py` | 210 | `B023` | Function definition does not bind loop variable `ref` |
| `tracker.py` | 442 | `BLE001` | Do not catch blind exception: `Exception` |
| `tracker.py` | 458 | `BLE001` | Do not catch blind exception: `Exception` |
| `tracker.py` | 548 | `UP031` | Use format specifiers instead of percent format |
| `tracker.py` | 551 | `UP031` | Use format specifiers instead of percent format |
| `tracker.py` | 553 | `UP031` | Use format specifiers instead of percent format |

_125 more issues not shown in Markdown; see the JSON report._

### walidboulanouar/freefall

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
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
| `bench_speed.py` | 380 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 459 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 655 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 783 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 786 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 932 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 987 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 1111 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 1144 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `bench_speed.py` | 1176 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `bench_speed.py` | 1235 | `I001` | Import block is un-sorted or un-formatted |
| `bench_speed.py` | 1263 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1268 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1286 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1287 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `bench_speed.py` | 1315 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `bench_speed.py` | 1414 | `SIM201` | Use `args.endpoint != "vad"` instead of `not args.endpoint == "vad"` |
| `bench_wait.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `bench_wait.py` | 51 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_wait.py` | 63 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_wait.py` | 64 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `bench_wait.py` | 502 | `PIE808` | Unnecessary `start` argument in `range` |
| `fill_cask.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `fill_cask.py` | 24 | `FURB167` | Use of regular expression alias `re.M` |
| `gate.py` | 1 | `EXE001` | Shebang is present but file is not executable |
| `gate.py` | 168 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 392 | `RUF100` | Unused `noqa` directive (non-enabled: `S202`) |
| `dmg_brain.py` | 394 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 429 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dmg_brain.py` | 613 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `agent_sim.py` | 171 | `UP041` | Replace aliased errors with `TimeoutError` |
| `record.py` | 125 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `runner.py` | 196 | `BLE001` | Do not catch blind exception: `Exception` |
| `runner.py` | 262 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 266 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `runner.py` | 280 | `UP036` | Version block is outdated for minimum Python version |
| `runner.py` | 283 | `I001` | Import block is un-sorted or un-formatted |
| `sim.py` | 317 | `RUF046` | Value being cast to `int` is already an integer |
| `sim.py` | 326 | `RUF046` | Value being cast to `int` is already an integer |
| `tart.py` | 30 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `tart.py` | 53 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `vocab.py` | 28 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `e2e_suite.py` | 35 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `latency_bench.py` | 207 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 208 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 211 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 216 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 219 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 224 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 225 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 230 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 231 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 232 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 237 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `latency_bench.py` | 266 | `PLW1510` | `subprocess.run` without explicit `check` argument |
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
| `executor.py` | 8 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `executor.py` | 87 | `BLE001` | Do not catch blind exception: `Exception` |
| `executor.py` | 167 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `executor.py` | 167 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 30 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `focus.py` | 43 | `FURB167` | Use of regular expression alias `re.M` |
| `focus.py` | 73 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 83 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 89 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 98 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 114 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 175 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 210 | `BLE001` | Do not catch blind exception: `Exception` |
| `focus.py` | 230 | `BLE001` | Do not catch blind exception: `Exception` |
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
| `app_status.py` | 77 | `FURB162` | Unnecessary timezone replacement with zero offset |
| `app_status.py` | 109 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `early.py` | 64 | `BLE001` | Do not catch blind exception: `Exception` |
| `early.py` | 191 | `BLE001` | Do not catch blind exception: `Exception` |
| `local_speech.py` | 28 | `UP035` | Import from `collections.abc` instead: `Callable`, `Iterable` |
| `sources.py` | 12 | `UP035` | Import from `collections.abc` instead: `AsyncIterator` |
| `stt.py` | 270 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 17 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Awaitable`, `Callable` |
| `voice.py` | 106 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 132 | `BLE001` | Do not catch blind exception: `Exception` |
| `voice.py` | 224 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 238 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 240 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `bench_live.py` | 312 | `SIM113` | Use `enumerate()` for index variable `seq` in `for` loop |
| `bench_live.py` | 684 | `BLE001` | Do not catch blind exception: `Exception` |
| `bench_live.py` | 697 | `ASYNC221` | Async functions should not run processes with blocking methods |
| `__init__.py` | 6 | `RUF022` | `__all__` is not sorted |
| `loop.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `loop.py` | 19 | `UP035` | Import from `collections.abc` instead: `AsyncIterator`, `Callable`, `Iterable` |
| `loop.py` | 88 | `FURB167` | Use of regular expression alias `re.I` |
| `loop.py` | 1003 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1017 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1039 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 1449 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `loop.py` | 1499 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1499 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 1506 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 1506 | `BLE001` | Do not catch blind exception: `BaseException` |
| `loop.py` | 2375 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2383 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2513 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `loop.py` | 2752 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `loop.py` | 2752 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2896 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2919 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 2964 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3078 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3091 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3138 | `UP037` | Remove quotes from type annotation |
| `loop.py` | 3539 | `BLE001` | Do not catch blind exception: `Exception` |
| `loop.py` | 3858 | `RUF059` | Unpacked variable `stopped` is never used |
| `loop.py` | 3859 | `BLE001` | Do not catch blind exception: `Exception` |
| `prompt.py` | 16 | `FURB167` | Use of regular expression alias `re.I` |
| `prompt.py` | 370 | `PERF402` | Use `list` or `list.copy` to create a copy of a list |
| `settle.py` | 322 | `BLE001` | Do not catch blind exception: `Exception` |
| `settle.py` | 375 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `settle.py` | 381 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `settle.py` | 419 | `C408` | Unnecessary `dict()` call (rewrite as a literal) |
| `backends.py` | 172 | `BLE001` | Do not catch blind exception: `Exception` |
| `backends.py` | 177 | `BLE001` | Do not catch blind exception: `Exception` |
| `capturer.py` | 7 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `capturer.py` | 94 | `BLE001` | Do not catch blind exception: `Exception` |
| `capturer.py` | 104 | `UP037` | Remove quotes from type annotation |
| `displays.py` | 17 | `RUF100` | Unused `noqa` directive (non-enabled: `N813`) |
| `ring.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `catalog.py` | 26 | `UP035` | Import from `collections.abc` instead: `Callable` |
| `catalog.py` | 66 | `UP017` | Use `datetime.UTC` alias |
| `catalog.py` | 212 | `SIM115` | Use a context manager for opening files |
| `cli.py` | 173 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 187 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 201 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `cli.py` | 205 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 256 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 267 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 313 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 351 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 362 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `cli.py` | 397 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 451 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `cli.py` | 731 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `cli.py` | 841 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 999 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1135 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1268 | `I001` | Import block is un-sorted or un-formatted |
| `cli.py` | 1341 | `BLE001` | Do not catch blind exception: `Exception` |
| `cli.py` | 1419 | `BLE001` | Do not catch blind exception: `Exception` |

_1137 more issues not shown in Markdown; see the JSON report._

