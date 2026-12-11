#!/usr/bin/env python3
"""Check a skill against the authoring rules a machine can verify.

Usage: python3 lint_skill.py <skill-directory>

Prints ERROR and WARN lines. Exits 1 if there are errors. Warnings are
heuristics: judge each one.
"""

import ast
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # run from any directory

from scripts.quick_validate import PORTABLE_PROPERTIES, validate_skill
from scripts.utils import parse_frontmatter, split_skill_md

# Limits from the authoring best practices
MAX_BODY_LINES = 500
CONTENTS_REQUIRED_ABOVE = 100
MIN_EVALS = 3
# A partial read such as `head -30` must still show the contents list
CONTENTS_WITHIN = 30

IGNORED_DIRS = {"__pycache__", "node_modules", "evals"}
VAGUE_NAMES = {"helper", "helpers", "utils", "tools", "documents", "data", "files"}
MONTHS = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
FENCE = re.compile(r"^(`{3,}|~{3,}).*?^\1[`~]*[ \t]*$", re.MULTILINE | re.DOTALL)
WINDOWS_PATH = re.compile(r"\b[\w.-]+\\[\w.\\-]*\.(?:py|md|js|ts|sh|json|txt|html)\b")
DATED = re.compile(rf"\b(?:before|after|until|since|as of)\s+(?:{MONTHS}\s+)?20\d\d\b", re.IGNORECASE)
PLACEHOLDER = re.compile(r"\b(?:TODO|FIXME|TBD)\b")


def bundled_files(root: Path) -> list[Path]:
    """Files that ship with the skill, relative to its root."""
    paths = (p.relative_to(root) for p in sorted(root.rglob("*")) if p.is_file())
    return [p for p in paths if not any(part in IGNORED_DIRS or part.startswith(".") for part in p.parts)]


def lint(root: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the skill at root."""
    valid, message = validate_skill(root, portable=False)
    if not valid:
        return [message], []

    errors: list[str] = []
    warnings: list[str] = []
    files = bundled_files(root)
    texts = {p: (root / p).read_text(encoding="utf-8", errors="replace") for p in files if p.suffix in {".md", ".py"}}
    skill_text = texts[Path("SKILL.md")]
    frontmatter_text, body = split_skill_md(skill_text)
    frontmatter = parse_frontmatter(frontmatter_text)

    check_frontmatter(root, frontmatter, errors, warnings)
    body_lines = len(body.strip().splitlines())
    if body_lines >= MAX_BODY_LINES:
        errors.append(f"SKILL.md body is {body_lines} lines; keep it under {MAX_BODY_LINES} by moving detail to references/")
    for path, text in texts.items():
        if path.suffix == ".md":
            check_markdown(root, path, text, skill_text, errors, warnings)
    check_python(files, texts, errors, warnings)
    check_mentions(files, texts, warnings)
    evals = count_evals(root)
    if evals < MIN_EVALS:
        warnings.append(f"evals/evals.json has {evals} evals; write at least {MIN_EVALS}")
    return errors, warnings


def check_frontmatter(root: Path, frontmatter: dict, errors: list[str], warnings: list[str]) -> None:
    name, description = frontmatter["name"].strip(), frontmatter["description"].strip()
    extra = sorted(set(frontmatter) - PORTABLE_PROPERTIES)
    if extra:
        warnings.append(f"Frontmatter keys only some hosts accept (packaging rejects them): {', '.join(extra)}")
    if name in VAGUE_NAMES:
        warnings.append(f"Name '{name}' is too vague; say what the skill does")
    if root.resolve().name != name:
        warnings.append(f"Folder '{root.resolve().name}' differs from name '{name}'")

    unquoted = re.sub(r"\"[^\"]*\"|(?<!\w)'[^']*'(?!\w)|“[^”]*”", "", description)
    if re.search(r"\bI\b|\byou can\b", unquoted, re.IGNORECASE):
        errors.append("Description is not in the third person (found 'I' or 'you can')")
    elif re.search(r"\b(?:we|our|my|you|your)\b", unquoted, re.IGNORECASE):
        warnings.append("Description may not be in the third person (found we/our/my/you/your)")
    if not re.search(r"\b(?:use|when|whenever)\b", unquoted, re.IGNORECASE):
        warnings.append("Description does not say when to use the skill ('Use when...')")


def check_markdown(root: Path, path: Path, text: str, skill_text: str, errors: list[str], warnings: list[str]) -> None:
    is_skill = path == Path("SKILL.md")
    if not is_skill and path.as_posix() not in skill_text:
        errors.append(f"{path} is not linked from SKILL.md; keep references one level deep")
    lines = text.splitlines()
    if not is_skill and len(lines) > CONTENTS_REQUIRED_ABOVE:
        if not any(re.match(r"#+ .*contents\b", line, re.IGNORECASE) for line in lines[:CONTENTS_WITHIN]):
            errors.append(f"{path} is {len(lines)} lines; add a '## Contents' list at the top")
    if re.fullmatch(r"(?:doc|file|page|ref)s?[-_]?\d*", path.stem, re.IGNORECASE):
        warnings.append(f"{path}: name the file after its contents")

    prose = FENCE.sub("", text)
    for target in re.findall(r"\]\(([^)\s]+)\)", prose):
        target = target.split("#")[0]
        if target and not re.match(r"[a-z]+:", target) and not (root / path.parent / target).exists():
            errors.append(f"{path}: broken link to {target}")
    for match in WINDOWS_PATH.findall(prose):
        errors.append(f"{path}: use forward slashes in '{match}'")
    for match in DATED.findall(prose):
        warnings.append(f"{path}: '{match}' will go out of date; move it to an old-patterns section")
    for match in sorted(set(PLACEHOLDER.findall(prose))):
        warnings.append(f"{path}: contains {match}")


def check_python(files: list[Path], texts: dict[Path, str], errors: list[str], warnings: list[str]) -> None:
    local = {p.stem for p in files if p.suffix == ".py"} | {part for p in files for part in p.parts[:-1]}
    docs = "\n".join(t for p, t in texts.items() if p.suffix == ".md").lower()
    for path, text in texts.items():
        if path.suffix != ".py":
            continue
        try:
            tree = ast.parse(text)
        except SyntaxError as e:
            errors.append(f"{path}: syntax error on line {e.lineno}: {e.msg}")
            continue
        if text.strip() and not ast.get_docstring(tree):
            warnings.append(f"{path}: add a docstring saying what it does and how to run it")
        imported: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                imported.add(node.module.split(".")[0])
        for package in sorted(imported - set(sys.stdlib_module_names) - local):
            if package.lower() not in docs:
                warnings.append(f"{path}: imports '{package}', which no instruction lists as a required package")


def check_mentions(files: list[Path], texts: dict[Path, str], warnings: list[str]) -> None:
    everything = {p: t for p, t in texts.items()}
    for path in files:
        if path.suffix == ".md" or path.name == "__init__.py" or path.name.upper().startswith("LICENSE"):
            continue
        needles = (path.name, path.stem) if path.suffix == ".py" else (path.name, f"{path.parent.as_posix()}/")
        if not any(n in text for p, text in everything.items() if p != path for n in needles):
            warnings.append(f"{path} is never mentioned; point to it or remove it")


def count_evals(root: Path) -> int:
    """Number of evals in evals/evals.json; 0 when missing or malformed."""
    try:
        evals = json.loads((root / "evals" / "evals.json").read_text(encoding="utf-8")).get("evals", [])
    except (OSError, json.JSONDecodeError, AttributeError):
        return 0
    return len(evals) if isinstance(evals, list) else 0


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 lint_skill.py <skill-directory>")
    root = Path(sys.argv[1])
    errors, warnings = lint(root)
    for error in errors:
        print(f"ERROR {error}")
    for warning in warnings:
        print(f"WARN  {warning}")
    print(f"{len(errors)} errors, {len(warnings)} warnings in {root}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
