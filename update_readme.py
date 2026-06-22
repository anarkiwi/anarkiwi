#!/usr/bin/env python3
"""Regenerate the research areas of README.md from repos.csv and GitHub descriptions."""

import csv
import json
import re
import subprocess
import sys
from itertools import groupby
from pathlib import Path

from tqdm import tqdm

ROOT = Path(__file__).parent
OWNER = "anarkiwi"
START, END = "<!-- research-areas:start -->", "<!-- research-areas:end -->"


def describe(repo):
    """Return (full name, description) of a public, unarchived, described repo."""
    full = repo if "/" in repo else f"{OWNER}/{repo}"
    info = json.loads(
        subprocess.run(
            ["gh", "api", f"repos/{full}"], check=True, capture_output=True, text=True
        ).stdout
    )
    for key in ("private", "archived"):
        if info[key]:
            sys.exit(f"{full} is {key}")
    if not info["description"]:
        sys.exit(f"{full} has no GitHub description")
    return full, info["description"].strip()


def link(title):
    """Return a markdown link to the heading GitHub renders for title."""
    slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
    return f"[{title}](#{slug})"


def render(rows):
    """Return the areas list with subsections and one section per area, in CSV order."""
    areas = ["### Research areas"]
    body = []
    for section, in_section in groupby(rows, key=lambda r: r["section"]):
        areas.append(f"- {link(section)}")
        body += ["", f"### {section}"]
        for subsection, in_sub in groupby(in_section, key=lambda r: r["subsection"]):
            if subsection:
                areas.append(f"  - {link(subsection)}")
                body.append(f"#### {subsection}")
            for row in in_sub:
                body.append(
                    f"- [{row['name'].split('/')[-1]}](https://github.com/{row['name']})"
                    f" — {row['description']}"
                )
    return "\n".join(areas + body)


def main():
    """Rewrite the marked region of README.md."""
    with open(ROOT / "repos.csv", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in tqdm(rows, desc="descriptions", unit="repo"):
        row["name"], row["description"] = describe(row["repo"])
    readme = ROOT / "README.md"
    head, rest = readme.read_text(encoding="utf-8").split(START)
    tail = rest.split(END)[1]
    readme.write_text(f"{head}{START}\n{render(rows)}\n{END}{tail}", encoding="utf-8")


if __name__ == "__main__":
    main()
