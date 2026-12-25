#!/usr/bin/env python3
"""Validate ai-film-drama-creator against the Agent Skills Open Standard (agentskills.io)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "ai-film-drama-creator"
SKILL_MD = SKILL_DIR / "SKILL.md"


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must begin with YAML frontmatter delimited by ---")
    raw_fm, body = match.group(1), match.group(2)

    fields: dict[str, str] = {}
    current_key: str | None = None
    multiline_parts: list[str] = []

    def flush() -> None:
        nonlocal current_key, multiline_parts
        if current_key is not None and multiline_parts:
            fields[current_key] = " ".join(p.strip() for p in multiline_parts).strip()
        current_key = None
        multiline_parts = []

    for line in raw_fm.splitlines():
        if re.match(r"^[a-zA-Z0-9_-]+:\s*", line):
            flush()
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-", ""):
                current_key = key
                multiline_parts = []
            else:
                fields[key] = val.strip('"').strip("'")
        elif current_key is not None and (line.startswith("  ") or line.strip() == ""):
            if line.strip():
                multiline_parts.append(line.strip())
    flush()
    return fields, body


def validate() -> list[str]:
    errors: list[str] = []

    if not SKILL_MD.exists():
        return [f"Missing required file: {SKILL_MD}"]

    text = SKILL_MD.read_text(encoding="utf-8")
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    name = fm.get("name", "")
    description = fm.get("description", "")

    if not name:
        errors.append("Frontmatter missing required field: name")
    elif not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name):
        errors.append(f"Invalid skill name '{name}': must be 1-64 lowercase alphanumeric/hyphen chars")
    elif name != SKILL_DIR.name:
        errors.append(f"Skill name '{name}' does not match directory name '{SKILL_DIR.name}'")

    if not description:
        errors.append("Frontmatter missing required field: description")
    elif len(description) > 1024:
        errors.append(f"Frontmatter description is {len(description)} chars (max 1024 per agentskills.io)")

    body_lines = len(body.splitlines())
    if body_lines > 500:
        errors.append(f"SKILL.md body is {body_lines} lines (recommended max 500 lines for progressive disclosure)")

    # Verify all relative markdown links resolve inside the skill folder
    for md_file in [SKILL_MD, *SKILL_DIR.rglob("*.md")]:
        content = md_file.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((\./[^)#]+)\)", content):
            resolved = (md_file.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {md_file.relative_to(ROOT)}: {target}")

    # Verify distribution manifests (Claude Code, Antigravity/.agents, OpenClaw/ClawHub)
    for rel in [
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        ".agents/skills.json",
        ".clawhub/manifest.json",
    ]:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing distribution manifest: {rel}")
        else:
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON in {rel}: {exc}")

    # Verify bundled Python helper scripts compile cleanly
    import py_compile
    for py_file in (SKILL_DIR / "scripts").glob("*.py"):
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Syntax error in bundled script {py_file.name}: {exc}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    text = SKILL_MD.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    ref_count = len(list((SKILL_DIR / "references").glob("*.md")))
    ex_count = len(list((SKILL_DIR / "examples").glob("*.md")))
    scr_count = len(list((SKILL_DIR / "scripts").glob("*.py")))
    print("Validation PASSED!")
    print(f"  Skill name        : {fm['name']}")
    print(f"  Description chars : {len(fm['description'])} / 1024")
    print(f"  SKILL.md lines    : {len(body.splitlines())} / 500")
    print(f"  Bundled files     : {ref_count} references + {ex_count} examples + {scr_count} scripts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
