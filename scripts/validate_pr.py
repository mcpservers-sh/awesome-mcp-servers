#!/usr/bin/env python3
"""Read-only pull request check for the README-based awesome list.

Usage:
  python3 scripts/validate_pr.py                  # check the current files
  python3 scripts/validate_pr.py --base-ref SHA   # also check lines added since SHA

Checks:
  - text files contain no banned words and no em dashes,
  - badge snippets link to the directory homepage, never to a listing page,
  - the stale note about swapping the badge link is gone,
  - README.md list entries follow the "- [Name](URL) - Description." format,
  - README.md lines added by a pull request do not add directory listing page
    links, which can return 404 until a listing is published,
  - README.md category counts are compared with the entries in each category (reported as a warning).

Exit code 1 means a failure. Nothing is written or executed from submissions.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "mcpservers.sh"
LISTING_PATH = "servers"
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".py", ".txt", ".svg"}

_STEM = "vet" + "ted"
BANNED_PHRASES = (
    "hand-" + _STEM,
    "actually " + _STEM,
    "actually " + "check" + "ed",
    _STEM,
)
EM_DASH = "\u2014"
SWAP_NOTE = re.compile(r"replace the link with your own", re.I)
HOMEPAGE = "https://" + DOMAIN

LISTING_LINK = re.compile(
    r"https?://(?:www\.)?" + re.escape(DOMAIN) + r"/" + LISTING_PATH + r"/[^\s)\"'>]+",
    re.I,
)
# A badge image, optionally wrapped in <picture>, inside an anchor.
BADGE_ANCHOR = re.compile(
    r"<a\s[^>]*href=\"([^\"]*)\"[^>]*>(?:(?!</a>).)*?listed-(?:light|dark)\.svg",
    re.I | re.S,
)
BADGE_MD = re.compile(
    r"\]\(([^)\s]+)\)\s*\)?\]\(([^)\s]+)\)",
)
ENTRY = re.compile(r"^- \[([^\]]+)\]\((https?://[^)\s]+)\) - \S.*$")
LINK_ITEM = re.compile(r"^- \[([^\]]+)\]\(([^)\s]+)\)\s*$")
COUNT_ITEM = re.compile(r"^- \[([^\]]+)\]\(#[^)]+\) \((\d+)\)\s*$")

NON_LIST_SECTIONS = {"Contents", "Guides", "Comparisons & Guides", "Get Listed & Get the Verified Badge", "Contributing", "License"}


def text_files():
    for path in sorted(ROOT.rglob("*")):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            yield path


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False)


def added_readme_lines(base_ref):
    result = git("diff", "--unified=0", base_ref, "--", "README.md")
    if result.returncode != 0:
        return None
    added = []
    new_line = 0
    for line in result.stdout.splitlines():
        if line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            new_line = int(m.group(1)) if m else 0
            continue
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            added.append((new_line, line[1:]))
            new_line += 1
    return added


def check_text_files(errors):
    for path in text_files():
        rel = path.relative_to(ROOT)
        if rel.as_posix() == "scripts/validate_pr.py":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        lowered = text.lower()
        for phrase in BANNED_PHRASES:
            if phrase in lowered:
                line = lowered.count("\n", 0, lowered.find(phrase)) + 1
                errors.append(f"{rel}:{line}: banned word found")
        if EM_DASH in text:
            line = text.count("\n", 0, text.find(EM_DASH)) + 1
            errors.append(f"{rel}:{line}: em dash found, use a comma, colon, or hyphen instead")
        if SWAP_NOTE.search(text):
            errors.append(f"{rel}: stale note telling makers to swap the badge link. Badge snippets must keep linking to {HOMEPAGE}")
        for m in BADGE_ANCHOR.finditer(text):
            href = m.group(1).strip().rstrip("/")
            if href != HOMEPAGE:
                line = text.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{line}: badge snippet links to {m.group(1)} instead of {HOMEPAGE}")
        for m in re.finditer(r"\[!\[([^\]]*)\]\(([^)]*listed-(?:light|dark)\.svg)\)\]\(([^)]+)\)", text):
            if m.group(3).strip().rstrip("/") != HOMEPAGE:
                line = text.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{line}: badge snippet links to {m.group(3)} instead of {HOMEPAGE}")


def readme_sections(lines):
    sections = []
    current = None
    for idx, line in enumerate(lines, 1):
        if line.startswith("## "):
            current = {"name": line[3:].strip(), "line": idx, "entries": []}
            sections.append(current)
        elif current is not None:
            current["entries"].append((idx, line))
    return sections


def check_readme(errors, warnings=None):
    warnings = warnings if warnings is not None else []
    path = ROOT / "README.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    sections = readme_sections(lines)
    counts = {}
    for section in sections:
        if section["name"] != "Contents":
            continue
        for _, line in section["entries"]:
            m = COUNT_ITEM.match(line)
            if m:
                counts[m.group(1)] = int(m.group(2))
    names = {s["name"] for s in sections}
    for section in sections:
        name = section["name"]
        if name in NON_LIST_SECTIONS:
            continue
        entries = []
        for idx, line in section["entries"]:
            if not line.startswith("- "):
                continue
            m = ENTRY.match(line)
            if not m:
                errors.append(f"README.md:{idx}: entry does not follow the format - [Name](URL) - Description.")
                continue
            entries.append(m.group(1))
        if name in counts and counts[name] != len(entries):
            warnings.append(f"README.md: contents lists {counts[name]} for {name}, but the section has {len(entries)} entries")
    for name in counts:
        if name not in names:
            warnings.append(f"README.md: contents mentions {name}, but there is no such section")
    return lines


def check_added_lines(base_ref, errors):
    added = added_readme_lines(base_ref)
    if added is None:
        errors.append(f"Could not diff README.md against {base_ref}")
        return
    lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
    section_of = {}
    current = None
    for idx, line in enumerate(lines, 1):
        if line.startswith("## "):
            current = line[3:].strip()
        section_of[idx] = current
    for idx, line in added:
        if not LISTING_LINK.search(line):
            continue
        section = section_of.get(idx)
        if line.startswith("- [") and section not in NON_LIST_SECTIONS:
            errors.append(
                f"README.md:{idx}: new entry adds a {DOMAIN}/{LISTING_PATH}/ listing link. "
                "Listing pages can return 404 until the listing is published, so leave that link for maintainers."
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-ref", default=os.environ.get("BASE_REF") or None)
    args = parser.parse_args()
    errors = []
    warnings = []
    check_text_files(errors)
    check_readme(errors, warnings)
    if args.base_ref:
        check_added_lines(args.base_ref, errors)
    for w in warnings:
        print(f"Warning: {w}")
    if errors:
        print("Validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1
    print("Validation passed: README format, badge snippets, and wording look good.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
