#!/usr/bin/env python3
"""Validate skill frontmatter and documentation links using only the stdlib."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README_FILES = (ROOT / "README.md", ROOT / "README.zh-CN.md")
REQUIRED_SKILLS = {
    "general-spec",
    "project-execute",
    "project-innovate",
    "project-plan",
    "project-research",
    "project-review",
}
BEHAVIOR_MARKERS = {
    "default execute approval": ("approves that plan by default", "默认视为批准该计划"),
    "user-selected task root": ("a project path you specified", "用户明确指定的项目路径"),
    "git worktree fallback": ("Git worktree root", "Git worktree 根目录"),
    "exclusive task creation": ("creates files exclusively", "独占且不覆盖的方式创建"),
    "creation blocker reporting": ("reports the blocker in its response", "在回复中报告阻塞"),
}
IMAGE_SRC = re.compile(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", re.IGNORECASE)
MARKDOWN_IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def validate_skill_frontmatter() -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(path.parent for path in (ROOT / "skills").glob("*/SKILL.md"))
    actual = {path.name for path in skill_dirs}
    for missing in sorted(REQUIRED_SKILLS - actual):
        errors.append(f"missing skill: skills/{missing}/SKILL.md")
    for extra in sorted(actual - REQUIRED_SKILLS):
        errors.append(f"unregistered skill directory: skills/{extra}/SKILL.md")

    for directory in skill_dirs:
        path = directory / "SKILL.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) < 4 or lines[0].strip() != "---":
            errors.append(f"{path.relative_to(ROOT)}: missing opening YAML frontmatter")
            continue
        try:
            closing = lines.index("---", 1)
        except ValueError:
            errors.append(f"{path.relative_to(ROOT)}: missing closing YAML frontmatter")
            continue
        fields = {}
        for line in lines[1:closing]:
            key, separator, value = line.partition(":")
            if separator:
                fields[key.strip()] = value.strip()
        expected_name = directory.name
        if fields.get("name") != expected_name:
            errors.append(f"{path.relative_to(ROOT)}: name must be {expected_name!r}")
        if not fields.get("description"):
            errors.append(f"{path.relative_to(ROOT)}: description must be non-empty")
    return errors


def validate_readmes() -> list[str]:
    errors: list[str] = []
    contents: list[str] = []
    for path in README_FILES:
        text = path.read_text(encoding="utf-8")
        contents.append(text)
        for source in IMAGE_SRC.findall(text) + MARKDOWN_IMAGE.findall(text):
            source = source.strip().split()[0].strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", source) or source.startswith(("#", "/")):
                continue
            target = (path.parent / source.split("#", 1)[0]).resolve()
            if not target.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing local image {source!r}")

    for label, marker in BEHAVIOR_MARKERS.items():
        for path, text, required in zip(README_FILES, contents, marker):
            if required not in text:
                errors.append(f"{path.relative_to(ROOT)}: missing {label} marker {required!r}")
    return errors


def main() -> int:
    errors = validate_skill_frontmatter() + validate_readmes()
    if errors:
        print("Documentation validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Documentation validation passed ({len(REQUIRED_SKILLS)} skills, {len(README_FILES)} READMEs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
