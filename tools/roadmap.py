"""Render release intent, without pretending to fetch live GitHub completion."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(plan):
    capabilities = {item["id"]: item["name"] for item in plan["capabilities"]}
    lines = [
        "# Planned capability roadmap",
        "",
        "Generated from `plan.json`; edit release intent there and run `python3 tools/roadmap.py`.",
        "This is a dependency/release plan, not live issue Status or proof of completion.",
        "",
        "| Milestone | Capability | Work | Prerequisites | Hosted issue |",
        "| --- | --- | --- | --- | --- |",
    ]
    for milestone in plan["milestones"]:
        for item in plan["work"]:
            if item["milestone"] != milestone["id"]:
                continue
            issue = f'[Issue]({item["issueUrl"]})' if item["issueUrl"] else "Not created"
            values = [milestone["id"], capabilities[item["capability"]],
                      f'{item["id"]}: {item["title"]}', ", ".join(item["dependsOn"]) or "—", issue]
            values = [value.replace("|", "&#124;").replace("\n", " ") for value in values]
            lines.append("| " + " | ".join(values) + " |")
    lines += ["", "See [adoption sequence and maintenance](../docs/roadmap.md).", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the checked-in table is stale")
    args = parser.parse_args()
    plan = json.loads((ROOT / "roadmap/plan.json").read_text(encoding="utf-8"))
    target = ROOT / "roadmap/README.md"
    expected = render(plan)
    if args.check:
        if not target.is_file() or target.read_text(encoding="utf-8") != expected:
            parser.exit(1, "Roadmap table is stale; run python3 tools/roadmap.py\n")
        print("Roadmap table is current")
    else:
        target.write_text(expected, encoding="utf-8", newline="\n")
        print("Wrote roadmap/README.md")


if __name__ == "__main__":
    main()
