#!/usr/bin/env python3
# Modified from anthropics/skills skill-creator (Apache-2.0); see LICENSE.txt and SKILL.md.
"""Validate a skill's SKILL.md frontmatter. Run lint_skill.py for the full check."""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # run from any directory

from scripts.utils import parse_frontmatter, split_skill_md

PORTABLE_PROPERTIES = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
RESERVED_WORDS = ("anthropic", "claude")
MAX_NAME = 64  # limits set by the Agent Skills spec
MAX_DESCRIPTION = 1024
MAX_COMPATIBILITY = 500


def validate_skill(skill_path, portable=True):
    """Return (valid, message). portable=True also rejects host-specific frontmatter keys."""
    skill_md = Path(skill_path) / "SKILL.md"
    if not skill_md.is_file():
        return False, f"SKILL.md not found in {skill_path}"
    try:
        frontmatter = parse_frontmatter(split_skill_md(skill_md.read_text(encoding="utf-8"))[0])
    except ValueError as e:
        return False, str(e)

    unexpected = set(frontmatter) - PORTABLE_PROPERTIES
    if portable and unexpected:
        return False, (
            f"Unexpected key(s) in SKILL.md frontmatter: {', '.join(sorted(unexpected))}. "
            f"Allowed properties are: {', '.join(sorted(PORTABLE_PROPERTIES))}"
        )

    for field in ("name", "description"):
        if field not in frontmatter:
            return False, f"Missing '{field}' in frontmatter"
        if not isinstance(frontmatter[field], str) or not frontmatter[field].strip():
            return False, f"'{field}' must be a non-empty string"

    name = frontmatter["name"].strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        return False, (
            f"Name '{name}' must be lowercase letters, digits, and single hyphens, "
            "without a hyphen at either end"
        )
    if len(name) > MAX_NAME:
        return False, f"Name is too long ({len(name)} characters). Maximum is {MAX_NAME}."
    reserved = [word for word in RESERVED_WORDS if word in name]
    if reserved:
        return False, f"Name '{name}' contains reserved word(s): {', '.join(reserved)}"

    description = frontmatter["description"].strip()
    if "<" in description or ">" in description:
        return False, "Description cannot contain angle brackets (< or >)"
    if len(description) > MAX_DESCRIPTION:
        return False, f"Description is too long ({len(description)} characters). Maximum is {MAX_DESCRIPTION}."

    compatibility = frontmatter.get("compatibility") or ""
    if not isinstance(compatibility, str) or len(compatibility) > MAX_COMPATIBILITY:
        return False, f"Compatibility must be a string of at most {MAX_COMPATIBILITY} characters"
    return True, "Skill is valid!"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 quick_validate.py <skill_directory>")
        sys.exit(1)
    valid, message = validate_skill(sys.argv[1])
    print(message)
    sys.exit(0 if valid else 1)
