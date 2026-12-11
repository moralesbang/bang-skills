# Modified from anthropics/skills skill-creator (Apache-2.0); see LICENSE.txt and SKILL.md.
"""Shared utilities for the skill-authoring scripts."""

import json
import re
from pathlib import Path

try:
    import yaml
except ImportError:  # PyYAML is optional: the fallback parser covers skill frontmatter
    yaml = None

FRONTMATTER = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL)


def split_skill_md(content: str) -> tuple[str, str]:
    """Split SKILL.md into (frontmatter text, body)."""
    match = FRONTMATTER.match(content)
    if not match:
        raise ValueError("SKILL.md must start with YAML frontmatter between two '---' lines")
    return match.group(1), content[match.end():]


def parse_frontmatter(text: str) -> dict:
    """Parse frontmatter with PyYAML when installed, otherwise with the fallback."""
    if yaml is None:
        return _parse_flat_yaml(text)
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML in frontmatter: {e}") from e
    if not isinstance(data, dict):
        raise ValueError("Frontmatter must be a YAML dictionary")
    return data


def _parse_flat_yaml(text: str) -> dict:
    """Parse top-level keys; nested mappings and lists are kept as raw text."""
    lines = text.splitlines()
    data: dict = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$", line)
        if not match:
            raise ValueError(f"Invalid YAML in frontmatter: cannot parse line {line!r}")
        key, value = match.group(1), (match.group(2) or "").strip()
        block = []
        while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t-"):
            block.append(lines[i].strip())
            i += 1
        block_text = " ".join(b for b in block if b)
        if re.fullmatch(r"[|>][+-]?", value):
            data[key] = block_text
        elif value:
            data[key] = _parse_scalar(key, f"{value} {block_text}".strip())
        else:
            data[key] = block_text
    return data


def _parse_scalar(key: str, value: str) -> str:
    if value.startswith('"'):
        try:
            return json.loads(value)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid YAML in frontmatter: bad double-quoted value for '{key}'") from e
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise ValueError(f"Invalid YAML in frontmatter: unclosed quote in '{key}'")
        return value[1:-1].replace("''", "'")
    if ": " in value or value.endswith(":") or " #" in value or value[0] in "@`%*&!":
        raise ValueError(f"Invalid YAML in frontmatter: quote the value of '{key}' (it contains YAML syntax)")
    return value


def parse_skill_md(skill_path: Path) -> tuple[str, str, str]:
    """Parse a SKILL.md file, returning (name, description, full_content)."""
    content = (skill_path / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(split_skill_md(content)[0])
    return str(frontmatter.get("name") or ""), str(frontmatter.get("description") or ""), content
