# Trending Python Repos: Lint Report (2026-12-14)

Static lint scan (`ruff check --isolated`, ruff 0.17.7, default rules) of public repos selected from GitHub's most-starred recently created Python projects. Repos were cloned shallow and never installed or executed.

## Summary

| Repo | Issues | Top rules | Files affected |
| :--- | ---: | :--- | ---: |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 1 | `I001` (1) | 1 |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 133 | `I001` (31), `C408` (29), `B023` (15) | 34 |
| [iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping) | 482 | `I001` (156), `BLE001` (71), `PLW1510` (42) | 111 |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 555 | `I001` (164), `RUF059` (126), `PLW1510` (57) | 175 |
| [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) | 198 | `RUF100` (60), `PLW1510` (40), `FURB167` (19) | 51 |

## Details

### baidu/Unlimited-SVG

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `infer_hf.py` | 1 | `I001` | Import block is un-sorted or un-formatted |

### gary23w/f-ck_data_brokers

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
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

### iamajmeena/neonclipping

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `action.py` | 9 | `I001` | Import block is un-sorted or un-formatted |
| `action.py` | 19 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `aiparts.py` | 185 | `BLE001` | Do not catch blind exception: `Exception` |
| `aiparts.py` | 192 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 1 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 4 | `F401` | `sys` imported but unused |
| `app.py` | 12 | `F401` | `yt_dlp` imported but unused |
| `app.py` | 39 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 55 | `B008` | Do not perform function call `File` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable |
| `app.py` | 60 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 73 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 79 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 103 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 105 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 122 | `RUF059` | Unpacked variable `m` is never used |
| `app.py` | 130 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 235 | `UP031` | Use format specifiers instead of percent format |
| `app.py` | 246 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `app.py` | 253 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 254 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 269 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `app.py` | 295 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 318 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 322 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `app.py` | 322 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 373 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 394 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 406 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 407 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 409 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 429 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 456 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 457 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 457 | `F841` | Local variable `e` is assigned to but never used |
| `app.py` | 472 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 500 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 549 | `UP034` | Avoid extraneous parentheses |
| `app.py` | 561 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 586 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `app.py` | 586 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 591 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 618 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 623 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 634 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `app.py` | 634 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 636 | `UP031` | Use format specifiers instead of percent format |
| `app.py` | 672 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 690 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 692 | `UP031` | Use format specifiers instead of percent format |
| `app.py` | 703 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 704 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 710 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 716 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `app.py` | 734 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `app.py` | 734 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 737 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 739 | `RUF059` | Unpacked variable `hf` is never used |
| `app.py` | 742 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `app.py` | 742 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 800 | `RUF013` | PEP 484 prohibits implicit `Optional` |
| `app.py` | 934 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 940 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 945 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 952 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 981 | `BLE001` | Do not catch blind exception: `Exception` |
| `app.py` | 983 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 985 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1023 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1026 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1030 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1037 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1039 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1039 | `F811` | Redefinition of unused `facecam_detect` from line 29: `facecam_detect` redefined here |
| `app.py` | 1044 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1045 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1046 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1047 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1048 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1051 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1053 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1056 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1059 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1061 | `I001` | Import block is un-sorted or un-formatted |
| `app.py` | 1067 | `I001` | Import block is un-sorted or un-formatted |
| `assistant.py` | 31 | `FURB167` | Use of regular expression alias `re.I` |
| `assistant.py` | 35 | `RUF046` | Value being cast to `int` is already an integer |
| `assistant.py` | 85 | `FURB167` | Use of regular expression alias `re.I` |
| `automation.py` | 107 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `automation.py` | 178 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `bundles.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `bundles.py` | 5 | `F401` | `time` imported but unused |
| `bundles.py` | 38 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `bundles.py` | 38 | `BLE001` | Do not catch blind exception: `Exception` |
| `campaign_deals.py` | 17 | `FURB167` | Use of regular expression alias `re.I` |
| `campaign_deals.py` | 151 | `UP017` | Use `datetime.UTC` alias |
| `captions.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `captions.py` | 18 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `captions.py` | 20 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `captions.py` | 20 | `BLE001` | Do not catch blind exception: `Exception` |
| `captions.py` | 36 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `captions.py` | 37 | `BLE001` | Do not catch blind exception: `Exception` |
| `captions.py` | 40 | `I001` | Import block is un-sorted or un-formatted |
| `captions.py` | 41 | `BLE001` | Do not catch blind exception: `Exception` |
| `captions.py` | 47 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `captions.py` | 47 | `BLE001` | Do not catch blind exception: `Exception` |
| `captions.py` | 92 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `captions.py` | 92 | `BLE001` | Do not catch blind exception: `Exception` |
| `captions.py` | 99 | `I001` | Import block is un-sorted or un-formatted |
| `captions.py` | 139 | `RUF046` | Value being cast to `int` is already an integer |
| `captions.py` | 203 | `I001` | Import block is un-sorted or un-formatted |
| `captions_yt.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `chat_replay.py` | 21 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 22 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 23 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 24 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 25 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 29 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 30 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 31 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 32 | `FURB167` | Use of regular expression alias `re.I` |
| `chat_replay.py` | 34 | `FURB167` | Use of regular expression alias `re.I` |
| `compat.py` | 8 | `I001` | Import block is un-sorted or un-formatted |
| `compat.py` | 12 | `I001` | Import block is un-sorted or un-formatted |
| `compat.py` | 53 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `compat.py` | 60 | `I001` | Import block is un-sorted or un-formatted |
| `compat.py` | 68 | `PIE810` | Call `startswith` once with a `tuple` |
| `compat.py` | 70 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `compat.py` | 90 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `cover.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `cover.py` | 9 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `cover.py` | 71 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `creators.py` | 23 | `I001` | Import block is un-sorted or un-formatted |
| `creators.py` | 52 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `creators.py` | 63 | `BLE001` | Do not catch blind exception: `Exception` |
| `creators.py` | 147 | `PERF102` | When using only the values of a dict use the `values()` method |
| `creators.py` | 175 | `BLE001` | Do not catch blind exception: `Exception` |
| `creators.py` | 191 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `creators.py` | 191 | `BLE001` | Do not catch blind exception: `Exception` |
| `curation.py` | 5 | `I001` | Import block is un-sorted or un-formatted |
| `curation.py` | 5 | `F401` | `math` imported but unused |
| `curation.py` | 39 | `FURB167` | Use of regular expression alias `re.I` |
| `curation.py` | 83 | `FURB167` | Use of regular expression alias `re.I` |
| `build_guides.py` | 26 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `build_guides.py` | 27 | `BLE001` | Do not catch blind exception: `Exception` |
| `build_guides.py` | 155 | `F541` | f-string without any placeholders |
| `build_guides.py` | 156 | `F541` | f-string without any placeholders |
| `make_shots.py` | 94 | `BLE001` | Do not catch blind exception: `Exception` |
| `make_shots.py` | 112 | `UP031` | Use format specifiers instead of percent format |
| `make_shots.py` | 168 | `BLE001` | Do not catch blind exception: `Exception` |
| `editor_export.py` | 147 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `encoders.py` | 8 | `I001` | Import block is un-sorted or un-formatted |
| `encoders.py` | 15 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `encoders.py` | 29 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `excite.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `excite.py` | 27 | `FURB167` | Use of regular expression alias `re.I` |
| `excite.py` | 28 | `FURB167` | Use of regular expression alias `re.I` |
| `facecam_detect.py` | 34 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `facecam_detect.py` | 49 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `friendly.py` | 44 | `FURB167` | Use of regular expression alias `re.I` |
| `frozen.py` | 27 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `glossary.py` | 20 | `FURB167` | Use of regular expression alias `re.S` |
| `highlights.py` | 12 | `I001` | Import block is un-sorted or un-formatted |
| `highlights.py` | 88 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `hooks.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `hooks.py` | 15 | `SIM905` | Consider using a list literal instead of `str.split` |
| `hooks.py` | 42 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `hooks.py` | 48 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `hooks.py` | 55 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `hooks.py` | 60 | `I001` | Import block is un-sorted or un-formatted |
| `hooks.py` | 121 | `I001` | Import block is un-sorted or un-formatted |
| `hooks.py` | 127 | `BLE001` | Do not catch blind exception: `Exception` |
| `intent.py` | 19 | `FURB167` | Use of regular expression alias `re.I` |
| `intent.py` | 20 | `FURB167` | Use of regular expression alias `re.I` |
| `intent.py` | 21 | `FURB167` | Use of regular expression alias `re.I` |
| `intent.py` | 22 | `FURB167` | Use of regular expression alias `re.I` |
| `jobs.py` | 2 | `I001` | Import block is un-sorted or un-formatted |
| `jobs.py` | 98 | `BLE001` | Do not catch blind exception: `Exception` |
| `layouts.py` | 67 | `BLE001` | Do not catch blind exception: `Exception` |
| `learn.py` | 8 | `I001` | Import block is un-sorted or un-formatted |
| `learn.py` | 29 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `learn.py` | 81 | `TRY004` | Prefer `TypeError` exception for invalid type |
| `live_clip.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `live_clip.py` | 38 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_clip.py` | 64 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `live_clip.py` | 87 | `W605` | Invalid escape sequence: `\:` |
| `live_clip.py` | 87 | `W605` | Invalid escape sequence: `\:` |
| `live_clip.py` | 114 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_clip.py` | 128 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_clip.py` | 146 | `SIM115` | Use a context manager for opening files |
| `live_clip.py` | 156 | `SIM115` | Use a context manager for opening files |
| `live_session.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `live_session.py` | 151 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_session.py` | 171 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_session.py` | 189 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_session.py` | 206 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `live_session.py` | 214 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `live_session.py` | 214 | `BLE001` | Do not catch blind exception: `Exception` |
| `live_session.py` | 229 | `SIM115` | Use a context manager for opening files |
| `live_session.py` | 231 | `SIM115` | Use a context manager for opening files |
| `live_session.py` | 256 | `UP031` | Use format specifiers instead of percent format |

_282 more issues not shown._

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

_355 more issues not shown._

### pierridotite/mobile-agent-testers

| File | Line | Rule | Message |
| :--- | ---: | :--- | :--- |
| `a11y.py` | 21 | `UP031` | Use format specifiers instead of percent format |
| `agent_status.py` | 12 | `I001` | Import block is un-sorted or un-formatted |
| `agent_status.py` | 17 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `agent_status.py` | 25 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `agent_status.py` | 30 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `agent_status.py` | 71 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 35 | `I001` | Import block is un-sorted or un-formatted |
| `crawl.py` | 35 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `crawl.py` | 36 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `crawl.py` | 42 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 44 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 46 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 52 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 54 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 58 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 60 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 62 | `FURB167` | Use of regular expression alias `re.I` |
| `crawl.py` | 173 | `FURB167` | Use of regular expression alias `re.S` |
| `replay_check.py` | 179 | `RUF007` | Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs |
| `screen.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `screen.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `screen.py` | 13 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `screen.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `screen.py` | 18 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `screen.py` | 77 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `screen.py` | 77 | `BLE001` | Do not catch blind exception: `Exception` |
| `screen.py` | 89 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `screen.py` | 89 | `BLE001` | Do not catch blind exception: `Exception` |
| `type.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `type.py` | 29 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `type.py` | 30 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `type.py` | 33 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `type.py` | 35 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `color_filter.py` | 58 | `RUF046` | Value being cast to `int` is already an integer |
| `compare.py` | 10 | `I001` | Import block is un-sorted or un-formatted |
| `compare.py` | 73 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `compare.py` | 77 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `compare.py` | 87 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `compare.py` | 99 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `dashboard.py` | 36 | `F401` | `xml.etree.ElementTree` imported but unused |
| `dashboard.py` | 43 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `dashboard.py` | 382 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `dashboard_demo.py` | 113 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `dashboard_demo.py` | 251 | `B023` | Function definition does not bind loop variable `lang` |
| `dashboard_demo.py` | 251 | `B023` | Function definition does not bind loop variable `W` |
| `dashboard_demo.py` | 252 | `B023` | Function definition does not bind loop variable `folder` |
| `dashboard_demo.py` | 253 | `B023` | Function definition does not bind loop variable `folder` |
| `dashboard_demo.py` | 253 | `B023` | Function definition does not bind loop variable `dark` |
| `dashboard_demo.py` | 254 | `B023` | Function definition does not bind loop variable `log` |
| `dashboard_demo.py` | 254 | `B023` | Function definition does not bind loop variable `folder` |
| `dashboard_demo.py` | 254 | `B023` | Function definition does not bind loop variable `W` |
| `draft_issues.py` | 14 | `I001` | Import block is un-sorted or un-formatted |
| `draft_issues.py` | 18 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `draft_issues.py` | 24 | `FURB167` | Use of regular expression alias `re.I` |
| `draft_issues.py` | 252 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `ecr_replay.py` | 28 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `ecr_replay.py` | 33 | `FURB167` | Use of regular expression alias `re.I` |
| `ecr_trace.py` | 131 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `ecr_trace.py` | 132 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `ecr_trace.py` | 199 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `ecr_trace.py` | 256 | `UP031` | Use format specifiers instead of percent format |
| `ecr_trace.py` | 256 | `FURB167` | Use of regular expression alias `re.S` |
| `ecr_trace.py` | 463 | `UP017` | Use `datetime.UTC` alias |
| `create_sim.py` | 4 | `I001` | Import block is un-sorted or un-formatted |
| `screen.py` | 7 | `I001` | Import block is un-sorted or un-formatted |
| `screen.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `screen.py` | 13 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `screen.py` | 19 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `screen.py` | 76 | `S110` | `try`-`except`-`pass` detected, consider logging the exception |
| `screen.py` | 76 | `BLE001` | Do not catch blind exception: `Exception` |
| `type.py` | 4 | `I001` | Import block is un-sorted or un-formatted |
| `type.py` | 10 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `type.py` | 16 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `map_diff.py` | 36 | `I001` | Import block is un-sorted or un-formatted |
| `map_diff.py` | 36 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `map_diff.py` | 37 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `map_diff.py` | 104 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `map_diff.py` | 120 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `map_stats.py` | 22 | `I001` | Import block is un-sorted or un-formatted |
| `map_stats.py` | 22 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `map_stats.py` | 23 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `matrix.py` | 12 | `SIM115` | Use a context manager for opening files |
| `matrix.py` | 33 | `SIM102` | Use a single `if` statement instead of nested `if` statements |
| `merge_screens.py` | 26 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `merge_screens.py` | 64 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `merge_screens.py` | 68 | `FURB167` | Use of regular expression alias `re.S` |
| `merge_screens.py` | 113 | `BLE001` | Do not catch blind exception: `Exception` |
| `notify.py` | 12 | `I001` | Import block is un-sorted or un-formatted |
| `notify.py` | 18 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `notify.py` | 85 | `BLE001` | Do not catch blind exception: `Exception` |
| `repair.py` | 25 | `F401` | `subprocess` imported but unused |
| `repair.py` | 26 | `F401` | `time` imported but unused |
| `repair.py` | 31 | `FURB167` | Use of regular expression alias `re.M` |
| `replay_set.py` | 34 | `F401` | `subprocess` imported but unused |
| `replay_set.py` | 40 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `replay_set.py` | 41 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `replay_set.py` | 42 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `replay_set.py` | 187 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `summarize.py` | 16 | `I001` | Import block is un-sorted or un-formatted |
| `summarize.py` | 193 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `summarize.py` | 230 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `summarize.py` | 235 | `FURB167` | Use of regular expression alias `re.S` |
| `summarize.py` | 236 | `BLE001` | Do not catch blind exception: `Exception` |
| `browser.py` | 100 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `browser.py` | 107 | `BLE001` | Do not catch blind exception: `Exception` |
| `browser.py` | 166 | `FURB167` | Use of regular expression alias `re.I` |
| `browser.py` | 281 | `FURB188` | Prefer `str.removeprefix()` over conditionally replacing with slice. |
| `browser.py` | 332 | `BLE001` | Do not catch blind exception: `Exception` |
| `test_a11y.py` | 8 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_agent_status.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_android_type.py` | 62 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_bug_report.py` | 30 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_build_args.py` | 38 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_build_args.py` | 61 | `RUF059` | Unpacked variable `args` is never used |
| `test_build_args.py` | 92 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_build_args.py` | 132 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_build_args.py` | 187 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_build_args.py` | 191 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_color_filter.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_compare.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_compare.py` | 81 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_crawl.py` | 11 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_crawl.py` | 27 | `RUF012` | Mutable default value for class attribute |
| `test_crawl.py` | 48 | `RUF059` | Unpacked variable `title` is never used |
| `test_crawl.py` | 127 | `RUF059` | Unpacked variable `folder` is never used |
| `test_crawl.py` | 127 | `RUF059` | Unpacked variable `crawler` is never used |
| `test_crawl.py` | 144 | `RUF059` | Unpacked variable `crawler` is never used |
| `test_crawl.py` | 200 | `RUF059` | Unpacked variable `phone` is never used |
| `test_crawl.py` | 220 | `I001` | Import block is un-sorted or un-formatted |
| `test_dashboard.py` | 15 | `I001` | Import block is un-sorted or un-formatted |
| `test_dashboard.py` | 15 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_dashboard.py` | 16 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_dashboard.py` | 84 | `F821` | Undefined name `trace` |
| `test_dashboard.py` | 88 | `F811` | Redefinition of unused `test_the_map_maker_is_marked_and_finds_a_screen_no_persona_reached` from line 64: `test_the_map_maker_is_marked_and_finds_a_screen_no_persona_reached` redefined here |
| `test_dashboard.py` | 97 | `F811` | Redefinition of unused `test_two_runs_open_together_with_distinct_keys` from line 73: `test_two_runs_open_together_with_distinct_keys` redefined here |
| `test_demo_pack.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_draft_issues.py` | 3 | `I001` | Import block is un-sorted or un-formatted |
| `test_draft_issues.py` | 9 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_draft_issues.py` | 10 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_draft_issues.py` | 72 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_draft_issues.py` | 200 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_ecr_replay.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_ecr_replay.py` | 53 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_replay.py` | 101 | `ISC004` | Unparenthesized implicit string concatenation in collection |
| `test_ecr_trace.py` | 13 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_ecr_trace.py` | 173 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_trace.py` | 207 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_trace.py` | 326 | `RUF059` | Unpacked variable `values` is never used |
| `test_ecr_trace.py` | 408 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_trace.py` | 446 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_trace.py` | 479 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_trace.py` | 510 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_ecr_trace.py` | 527 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_goal_check.py` | 12 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_llm_env.py` | 20 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_llm_env.py` | 61 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_map_diff.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_map_diff.py` | 15 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_map_diff.py` | 16 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_map_diff.py` | 22 | `RUF012` | Mutable default value for class attribute |
| `test_matrix.py` | 25 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_matrix.py` | 39 | `FURB167` | Use of regular expression alias `re.S` |
| `test_merge_screens.py` | 13 | `I001` | Import block is un-sorted or un-formatted |
| `test_merge_screens.py` | 13 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_merge_screens.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_notify.py` | 16 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_notify.py` | 17 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_notify.py` | 18 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_notify.py` | 147 | `RUF059` | Unpacked variable `shown` is never used |
| `test_repair.py` | 13 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_repair.py` | 14 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_repair.py` | 92 | `RUF059` | Unpacked variable `printed` is never used |
| `test_repair.py` | 116 | `RUF015` | Prefer `next(...)` over single element slice |
| `test_repair.py` | 119 | `RUF015` | Prefer `next(...)` over single element slice |
| `test_repair.py` | 138 | `RUF015` | Prefer `next(...)` over single element slice |
| `test_replay_set.py` | 13 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_replay_set.py` | 126 | `RUF015` | Prefer `next(...)` over single element slice |
| `test_replay_set.py` | 232 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_replay_set.py` | 250 | `RUF100` | Unused `noqa` directive (non-enabled: `E731`) |
| `test_results_pipeline.py` | 71 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_results_pipeline.py` | 102 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_results_pipeline.py` | 165 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_results_pipeline.py` | 199 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_results_pipeline.py` | 210 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_setup.py` | 49 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_skill_copy.py` | 10 | `FURB167` | Use of regular expression alias `re.M` |
| `test_summarize.py` | 15 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_summarize.py` | 99 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_summarize.py` | 223 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_summarize.py` | 233 | `RUF012` | Mutable default value for class attribute |
| `test_summarize.py` | 290 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_web.py` | 24 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_web.py` | 25 | `RUF100` | Unused `noqa` directive (non-enabled: `E402`) |
| `test_web.py` | 134 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_web.py` | 213 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_web.py` | 317 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_web.py` | 324 | `PLW1510` | `subprocess.run` without explicit `check` argument |
| `test_web.py` | 368 | `PLW1510` | `subprocess.run` without explicit `check` argument |

