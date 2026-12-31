#!/usr/bin/env python3
"""Validate all skills under skills/*/ for frontmatter, relative links, and local-path leaks."""

from __future__ import annotations

import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO_ROOT, "skills")

LOCAL_PATH_PATTERNS = [
    re.compile(r"/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"/home/[A-Za-z0-9._-]+/"),
    re.compile(r"[A-Za-z]:\\\\"),
]
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
LINK_RE = re.compile(r"\]\(([^)]+)\)")


def check_frontmatter(skill_md: str, rel: str, errors: list[str]) -> None:
    text = open(skill_md, encoding="utf-8").read()
    m = FRONTMATTER_RE.match(text)
    if not m:
        errors.append(f"{rel}: missing YAML frontmatter")
        return
    fm = m.group(1)
    if not re.search(r"^name:\s*\S+", fm, re.M):
        errors.append(f"{rel}: frontmatter missing 'name'")
    if not re.search(r"^description:\s*\S+", fm, re.M):
        errors.append(f"{rel}: frontmatter missing 'description'")


def check_markdown_file(path: str, rel: str, errors: list[str]) -> None:
    text = open(path, encoding="utf-8").read()
    for pat in LOCAL_PATH_PATTERNS:
        if pat.search(text):
            errors.append(f"{rel}: contains local absolute path matching {pat.pattern}")
    base_dir = os.path.dirname(path)
    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0].strip("<>")
        if not clean:
            continue
        resolved = os.path.normpath(os.path.join(base_dir, clean))
        if not os.path.exists(resolved):
            errors.append(f"{rel}: broken relative link -> {target}")


def main() -> int:
    errors: list[str] = []
    if not os.path.isdir(SKILLS_DIR):
        print("ERROR: skills/ directory not found", file=sys.stderr)
        return 1

    skill_dirs = sorted(
        d for d in os.listdir(SKILLS_DIR)
        if os.path.isdir(os.path.join(SKILLS_DIR, d)) and not d.startswith(".")
    )
    if not skill_dirs:
        print("ERROR: no skills found under skills/", file=sys.stderr)
        return 1

    for name in skill_dirs:
        sdir = os.path.join(SKILLS_DIR, name)
        skill_md = os.path.join(sdir, "SKILL.md")
        if not os.path.isfile(skill_md):
            errors.append(f"skills/{name}: missing SKILL.md")
            continue
        check_frontmatter(skill_md, f"skills/{name}/SKILL.md", errors)
        for dp, _, fns in os.walk(sdir):
            for fn in sorted(fns):
                if fn.endswith(".md"):
                    fp = os.path.join(dp, fn)
                    rel = os.path.relpath(fp, REPO_ROOT)
                    check_markdown_file(fp, rel, errors)

    readme = os.path.join(REPO_ROOT, "README.md")
    if os.path.isfile(readme):
        check_markdown_file(readme, "README.md", errors)

    if errors:
        print("Skill check FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(skill_dirs)} skill(s): {', '.join(skill_dirs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
