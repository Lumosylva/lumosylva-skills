#!/usr/bin/env python3
"""Validate skill frontmatter and documentation links using only the stdlib."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README_FILES = (
    ROOT / "README.md",
    ROOT / "README.zh-CN.md",
    ROOT / "README.zh-TW.md",
    ROOT / "README.ja.md",
    ROOT / "README.ko.md",
)
REQUIRED_SKILLS = {
    "general-spec",
    "project-execute",
    "project-innovate",
    "project-plan",
    "project-research",
    "project-review",
}
BEHAVIOR_MARKERS = {
    "README.md": {
        "approval": "approves that plan by default",
        "user path": "a project path you specified",
        "git root": "Git worktree root",
        "exclusive create": "creates files exclusively",
        "blocker report": "reports the blocker in its response",
    },
    "README.zh-CN.md": {
        "approval": "默认视为批准该计划",
        "user path": "用户明确指定的项目路径",
        "git root": "Git worktree 根目录",
        "exclusive create": "独占且不覆盖的方式创建",
        "blocker report": "在回复中报告阻塞",
    },
    "README.zh-TW.md": {
        "approval": "預設視為核准該計畫",
        "user path": "使用者明確指定的專案路徑",
        "git root": "Git worktree 根目錄",
        "exclusive create": "獨占且不覆寫的方式建立",
        "blocker report": "在回覆中說明阻塞",
    },
    "README.ja.md": {
        "approval": "既定で計画の承認を意味します",
        "user path": "ユーザーが指定したプロジェクトパス",
        "git root": "Git worktree のルート",
        "exclusive create": "排他的かつ上書きなしで作成",
        "blocker report": "返信でブロッカーを報告します",
    },
    "README.ko.md": {
        "approval": "기본적으로 계획 승인을 의미합니다",
        "user path": "사용자가 지정한 프로젝트 경로",
        "git root": "Git worktree 루트",
        "exclusive create": "독점적이고 덮어쓰지 않는 방식으로 만들며",
        "blocker report": "응답에서 차단 사유를 알립니다",
    },
}
IMAGE_SRC = re.compile(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", re.IGNORECASE)
MARKDOWN_IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
LANGUAGE_READMES = tuple(path.name for path in README_FILES)
README_LINK = re.compile(r"<a\b[^>]*\bhref=[\"']([^\"']+)[\"']", re.IGNORECASE)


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
        linked_readmes = {target for target in README_LINK.findall(text)}
        for language_readme in LANGUAGE_READMES:
            if language_readme not in linked_readmes:
                errors.append(f"{path.relative_to(ROOT)}: missing language link to {language_readme}")
        for source in IMAGE_SRC.findall(text) + MARKDOWN_IMAGE.findall(text):
            source = source.strip().split()[0].strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", source) or source.startswith(("#", "/")):
                continue
            target = (path.parent / source.split("#", 1)[0]).resolve()
            if not target.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing local image {source!r}")

    for path, text in zip(README_FILES, contents):
        for label, required in BEHAVIOR_MARKERS[path.name].items():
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
    print(f"Documentation validation passed ({len(REQUIRED_SKILLS)} skills, {len(README_FILES)} language READMEs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
