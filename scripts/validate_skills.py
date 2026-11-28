#!/usr/bin/env python3
"""Validate every SKILL.md in this repository.

Stdlib only, so it runs anywhere Python 3.8+ does, including a bare
GitHub Actions runner. Exits 1 on the first batch of errors found.

Checks
------
1.  skills/<dir>/SKILL.md exists and <dir> is a valid skill name.
2.  Frontmatter is fenced with --- and parses as simple `key: value` lines.
3.  Frontmatter keys are exactly {name, description}. Anything else is
    rejected, because harnesses disagree about unknown keys and a skill that
    loads in one agent but not another is worse than no skill.
4.  name matches ^[a-z0-9]+(-[a-z0-9]+)*$ and equals the directory name.
5.  description is <= 1024 characters, starts with "Use when", and does not
    summarise the skill's workflow.
6.  Body is <= 200 lines.
7.  No <details> blocks: some harnesses render them as literal text.
8.  Relative links in the body resolve.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
WORKFLOW_WORDS = (
    "first,",
    "then ",
    "step 1",
    "you should",
    "the skill will",
    "this skill",
)

MAX_DESCRIPTION = 1024
MAX_BODY_LINES = 200


class Failure(Exception):
    pass


def parse_frontmatter(text: str, path: Path) -> tuple[dict[str, str], list[str], int]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise Failure(f"{path}: file must start with a --- frontmatter fence")

    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise Failure(f"{path}: frontmatter is never closed with ---") from None

    meta: dict[str, str] = {}
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if ":" not in raw:
            raise Failure(f"{path}: frontmatter line is not `key: value`: {raw!r}")
        key, value = raw.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if not key or not value:
            raise Failure(f"{path}: empty key or value in frontmatter: {raw!r}")
        if key in meta:
            raise Failure(f"{path}: duplicate frontmatter key {key!r}")
        meta[key] = value

    body = lines[end + 1 :]
    return meta, body, end + 1


def check_frontmatter(meta: dict[str, str], path: Path, dirname: str) -> list[str]:
    errors: list[str] = []

    extra = sorted(set(meta) - {"name", "description"})
    if extra:
        errors.append(
            f"{path}: unsupported frontmatter key(s) {', '.join(extra)}. "
            "Only `name` and `description` are portable."
        )
    for required in ("name", "description"):
        if required not in meta:
            errors.append(f"{path}: missing required frontmatter key {required!r}")

    name = meta.get("name", "")
    if name:
        if not NAME_RE.match(name):
            errors.append(
                f"{path}: name {name!r} must be lowercase letters, digits and "
                "single hyphens."
            )
        if name != dirname:
            errors.append(
                f"{path}: name {name!r} must match its directory {dirname!r}."
            )

    desc = meta.get("description", "")
    if desc:
        if len(desc) > MAX_DESCRIPTION:
            errors.append(
                f"{path}: description is {len(desc)} chars, limit {MAX_DESCRIPTION}."
            )
        if not desc.lower().startswith("use when"):
            errors.append(f"{path}: description must start with 'Use when'.")
        lowered = desc.lower()
        for word in WORKFLOW_WORDS:
            if word in lowered:
                errors.append(
                    f"{path}: description summarises the workflow ({word!r}). "
                    "State only the situations that should trigger the skill."
                )

    return errors


def check_body(body: list[str], path: Path) -> list[str]:
    errors: list[str] = []

    if len(body) > MAX_BODY_LINES:
        errors.append(
            f"{path}: body is {len(body)} lines, limit {MAX_BODY_LINES}. "
            "Move heavy reference into a sibling file."
        )

    text = "\n".join(body)
    if "<details>" in text.lower():
        errors.append(
            f"{path}: contains <details>. Some harnesses render it as literal "
            "text; use a plain heading instead."
        )

    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        resolved = (path.parent / target.split("#", 1)[0]).resolve()
        if not resolved.exists():
            errors.append(f"{path}: relative link does not resolve: {target}")

    return errors


def validate(skill_dir: Path) -> list[str]:
    path = skill_dir / "SKILL.md"
    if not path.is_file():
        return [f"{skill_dir}: missing SKILL.md"]

    try:
        meta, body, _ = parse_frontmatter(path.read_text(encoding="utf-8"), path)
    except Failure as exc:
        return [str(exc)]

    errors = check_frontmatter(meta, path, skill_dir.name)
    errors.extend(check_body(body, path))
    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"error: no skills/ directory at {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        print("error: skills/ contains no skill directories", file=sys.stderr)
        return 1

    errors: list[str] = []
    for skill_dir in skill_dirs:
        errors.extend(validate(skill_dir))

    for error in errors:
        print(f"✗ {error}", file=sys.stderr)

    if errors:
        print(f"\n{len(errors)} problem(s) in {len(skill_dirs)} skill(s).", file=sys.stderr)
        return 1

    names = ", ".join(p.name for p in skill_dirs)
    print(f"✓ {len(skill_dirs)} skills valid: {names}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
