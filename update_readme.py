#!/usr/bin/env python3
"""Regenerate the research areas of README.md from repos.csv and GitHub descriptions.

GitHub is the authority on names and archival: renamed repos are renamed in repos.csv,
and archived repos are listed together after the research areas.
"""

import csv
import json
import re
import subprocess
import sys
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).parent
OWNER = "anarkiwi"
START, END = "<!-- research-areas:start -->", "<!-- research-areas:end -->"
ARCHIVED = "Archived projects"


def describe(repos):
    """Return GitHub's record of each repo, in order, from one GraphQL query."""
    fields = "nameWithOwner description isArchived isPrivate"
    query = " ".join(
        f"r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)})"
        f" {{ {fields} }}"
        for i, (owner, name) in enumerate(
            (f"{OWNER}/{repo}" if "/" not in repo else repo).split("/")
            for repo in repos
        )
    )
    data = json.loads(
        subprocess.run(
            ["gh", "api", "graphql", "-f", f"query={{ {query} }}"],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        ).stdout
    )["data"]
    infos = [data[f"r{i}"] for i in range(len(repos))]
    for info in infos:
        if info["isPrivate"]:
            sys.exit(f"{info['nameWithOwner']} is private")
        if not info["description"]:
            sys.exit(f"{info['nameWithOwner']} has no GitHub description")
    return infos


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
    """Rewrite repos.csv with current names and the marked region of README.md."""
    repos = ROOT / "repos.csv"
    with open(repos, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row, info in zip(rows, describe([row["repo"] for row in rows])):
        row["name"] = info["nameWithOwner"]
        row["description"] = info["description"].strip()
        row["archived"] = info["isArchived"]
        row["repo"] = row["name"].removeprefix(f"{OWNER}/")
    with open(repos, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle, ["repo", "section", "subsection"], extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        if row["archived"]:
            row["section"], row["subsection"] = ARCHIVED, ""
    rows.sort(key=lambda r: r["archived"])
    readme = ROOT / "README.md"
    head, rest = readme.read_text(encoding="utf-8").split(START)
    tail = rest.split(END)[1]
    readme.write_text(f"{head}{START}\n{render(rows)}\n{END}{tail}", encoding="utf-8")


if __name__ == "__main__":
    main()
