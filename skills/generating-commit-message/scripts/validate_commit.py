#!/usr/bin/env python3
"""Validate a Conventional Commits message read from stdin.

Usage: python3 scripts/validate_commit.py < message.txt

Exits 0 and prints "OK" when the message is valid. Otherwise exits 1 and
prints one line per problem, each saying how to fix it.
"""
import re
import sys

TYPES = (
    "build", "chore", "ci", "docs", "feat", "fix",
    "perf", "refactor", "revert", "style", "test",
)

# 72 keeps the header readable in `git log --oneline` and GitHub's
# commit list, which truncates longer subjects.
MAX_HEADER = 72

# Same limit for body lines: git indents them by 4 in `git log`, so 72
# still fits an 80-column terminal.
MAX_BODY_LINE = 72

HEADER_RE = re.compile(
    r"^(?P<type>[A-Za-z]+)(?:\([^()\s]+\))?(?P<bang>!)?: (?P<desc>\S.*)$"
)
# Lines that may exceed the limit because wrapping would break them: a single
# long word such as a URL (optionally after "- " or "Refs: "), and "*-by:" trailers.
UNWRAPPABLE_RE = re.compile(r"^(?:(?:[-*]|[\w-]+:) )?\S+$|^[\w-]+-by: ", re.I)


def validate(message):
    lines = message.strip("\n").splitlines()
    if not lines:
        return ["Message is empty."]

    header = lines[0]
    match = HEADER_RE.match(header)
    if not match:
        return [
            f"Header {header!r} must look like 'type(scope): description' "
            "or 'type: description', with exactly one space after the colon."
        ]

    errors = []
    if match["type"].lower() in TYPES and match["type"] not in TYPES:
        errors.append(f"Write the type in lowercase: {match['type'].lower()!r}.")
    elif match["type"] not in TYPES:
        errors.append(
            f"Unknown type {match['type']!r}. Use one of: {', '.join(TYPES)}."
        )
    if len(header) > MAX_HEADER:
        errors.append(
            f"Header is {len(header)} characters; shorten it to {MAX_HEADER} or fewer."
        )
    desc = match["desc"]
    if desc[0].isupper():
        errors.append(f"Start the description in lowercase: {desc!r}.")
    if desc.rstrip().endswith("."):
        errors.append("Remove the trailing period from the description.")

    if len(lines) > 1 and lines[1].strip():
        errors.append("Add a blank line between the header and the body.")

    for number, line in enumerate(lines[2:], start=3):
        if len(line) > MAX_BODY_LINE and not UNWRAPPABLE_RE.match(line):
            errors.append(
                f"Line {number} is {len(line)} characters; wrap it at {MAX_BODY_LINE}."
            )

    has_breaking_footer = any(
        re.match(r"BREAKING[ -]CHANGE: \S", line) for line in lines[1:]
    )
    if match["bang"] and not has_breaking_footer:
        errors.append(
            "Header has '!' but no 'BREAKING CHANGE: <how to migrate>' footer."
        )
    if has_breaking_footer and not match["bang"]:
        errors.append("Message has a BREAKING CHANGE footer; add '!' before the colon.")

    return errors


def main():
    errors = validate(sys.stdin.read())
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
