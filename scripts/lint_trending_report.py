#!/usr/bin/env python3
"""Turn ruff JSON output for scanned public repos into a markdown report.

Usage: python scripts/lint_trending_report.py <json_dir> <report_out.md> --date YYYY-MM-DD
Each <name>.ruff.json is produced by:  ruff check --isolated --output-format json .
Scanning is static only: repos are never installed or executed.
"""
import argparse
import collections
import glob
import json
import os

PRETTY = {
    "gary23w_f-ck_data_brokers": "gary23w/f-ck_data_brokers",
    "microsoft_FreeHand": "microsoft/FreeHand",
    "baidu_Unlimited-SVG": "baidu/Unlimited-SVG",
    "pierridotite_mobile-agent-testers": "pierridotite/mobile-agent-testers",
    "iamajmeena_neonclipping": "iamajmeena/neonclipping",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json_dir")
    ap.add_argument("report_out")
    ap.add_argument("--date", required=True)
    args = ap.parse_args()

    lines = [
        f"# Trending Python Repos: Lint Report ({args.date})",
        "",
        "Static lint scan (`ruff check --isolated`, ruff 0.17.7, default rules) of public repos "
        "selected from GitHub's most-starred recently created Python projects. Repos were cloned "
        "shallow and never installed or executed.",
        "",
        "## Summary",
        "",
        "| Repo | Issues | Top rules | Files affected |",
        "| :--- | ---: | :--- | ---: |",
    ]
    details = []
    for path in sorted(glob.glob(os.path.join(args.json_dir, "*.ruff.json"))):
        key = os.path.basename(path).replace(".ruff.json", "")
        repo = PRETTY.get(key, key)
        with open(path, encoding="utf-8", errors="replace") as fh:
            issues = json.load(fh)
        rules = collections.Counter(i["code"] for i in issues)
        files = collections.Counter(i["filename"] for i in issues)
        top = ", ".join(f"`{r}` ({n})" for r, n in rules.most_common(3)) or "none"
        lines.append(f"| [{repo}](https://github.com/{repo}) | {len(issues)} | {top} | {len(files)} |")
        details.append((repo, issues))

    lines += ["", "## Details", ""]
    for repo, issues in details:
        lines += [f"### {repo}", ""]
        if not issues:
            lines += ["No issues found.", ""]
            continue
        lines += ["| File | Line | Rule | Message |", "| :--- | ---: | :--- | :--- |"]
        for i in issues[:200]:
            loc = i["location"]["row"]
            fname = i["filename"].split(os.sep + "tmp" + os.sep)[-1]
            msg = i["message"].replace("|", "\\|")
            lines.append(f"| `{os.path.basename(i['filename'])}` | {loc} | `{i['code']}` | {msg} |")
        if len(issues) > 200:
            lines.append(f"\n_{len(issues) - 200} more issues not shown._")
        lines.append("")

    os.makedirs(os.path.dirname(args.report_out) or ".", exist_ok=True)
    with open(args.report_out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote", args.report_out)


if __name__ == "__main__":
    main()
