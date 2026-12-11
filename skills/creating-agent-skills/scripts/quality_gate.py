#!/usr/bin/env python3
"""Create and check the quality-gate record for a skill.

Usage:
    python3 quality_gate.py start <workspace>
    python3 quality_gate.py check {design,release} <workspace> --skill <skill-directory>

`start` writes <workspace>/gates.json without overwriting an existing one.
`check` exits 1 and lists every open item. The release gate also requires the
design gate and a clean lint.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # run from any directory

from scripts.lint_skill import MIN_EVALS, count_evals, lint

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "gates-template.json"
CLOSED = {"pass", "waived", "na"}
STATUSES = CLOSED | {"pending", "fail"}


def start(workspace: Path) -> None:
    record = workspace / "gates.json"
    if record.exists():
        print(f"{record} already exists; keeping it")
        return
    workspace.mkdir(parents=True, exist_ok=True)
    record.write_text(TEMPLATE.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Created {record}. Set each item's status and evidence.")


def load_record(workspace: Path) -> dict:
    record = workspace / "gates.json"
    try:
        data = json.loads(record.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"{record} not found. Run: python3 quality_gate.py start {workspace}")
    except json.JSONDecodeError as e:
        sys.exit(f"{record} is not valid JSON: line {e.lineno}, {e.msg}")
    if not isinstance(data, dict):
        sys.exit(f"{record} must be a JSON object with 'design' and 'release'")
    return data


def open_items(gate: str, record: dict) -> list[str]:
    """Problems with one gate. The template, not the record, defines which items exist."""
    problems = []
    for item_id, item in json.loads(TEMPLATE.read_text(encoding="utf-8"))[gate].items():
        entry = record.get(gate, {}).get(item_id, {})
        status, evidence = entry.get("status", "pending"), str(entry.get("evidence", "")).strip()
        if status not in STATUSES:
            problems.append(f"{item_id} has unknown status '{status}'; use one of {', '.join(sorted(STATUSES))}")
        elif status not in CLOSED:
            problems.append(f"{item_id} {status}: {item['check']}" + (f" ({evidence})" if evidence else ""))
        elif not evidence:
            problems.append(f"{item_id} is '{status}' without evidence: {item['check']}")
    return problems


def check(gate: str, workspace: Path, skill: Path) -> None:
    record = load_record(workspace)
    gates = ["design"] if gate == "design" else ["design", "release"]
    problems = [problem for name in gates for problem in open_items(name, record)]
    if record.get("design", {}).get("D4", {}).get("status") == "pass" and count_evals(skill) < MIN_EVALS:
        problems.append(f"D4 is 'pass' but {skill}/evals/evals.json has fewer than {MIN_EVALS} evals")
    if gate == "release":
        errors, warnings = lint(skill)
        problems += [f"lint: {error}" for error in errors]
        for warning in warnings:
            print(f"WARN  {warning}")

    for name in gates:
        for item_id, entry in record.get(name, {}).items():
            if entry.get("status") == "waived":
                print(f"WAIVED {item_id}: {entry.get('evidence', '')}")
    for problem in problems:
        print(f"OPEN  {problem}")
    print(f"{gate.upper()} GATE: {'open, ' + str(len(problems)) + ' to resolve' if problems else 'passed'}")
    sys.exit(1 if problems else 0)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create and check a skill's quality-gate record")
    commands = parser.add_subparsers(dest="command", required=True)
    starting = commands.add_parser("start", help="create <workspace>/gates.json")
    starting.add_argument("workspace", type=Path)
    checking = commands.add_parser("check", help="check one gate")
    checking.add_argument("gate", choices=["design", "release"])
    checking.add_argument("workspace", type=Path)
    checking.add_argument("--skill", type=Path, required=True, help="skill directory")
    args = parser.parse_args()
    if args.command == "start":
        start(args.workspace)
    else:
        check(args.gate, args.workspace, args.skill)


if __name__ == "__main__":
    main()
