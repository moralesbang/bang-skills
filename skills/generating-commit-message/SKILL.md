---
name: Generating commit message
description: Generates a commit message using conventional-commit specification. Use when want to needing a message commit
model: haiku
effort: medium
---

# Generating commit message 

## Genera message
Take the the changes diff and generate the commit message should be structured as follows:

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]

```

The commit contains the following structural elements:

1. fix: a commit of the type fix patches a bug in your codebase (this correlates with PATCH in Semantic Versioning).
2. feat: a commit of the type feat introduces a new feature to the codebase (this correlates with MINOR in Semantic Versioning).
3. BREAKING CHANGE: a commit that has a footer BREAKING CHANGE:, or appends a ! after the type/scope, introduces a breaking API change (correlating with MAJOR in Semantic Versioning). A BREAKING CHANGE can be part of commits of any type.
4. types other than fix: and feat: are allowed, for example: `build:`, `chore:`, `ci:`, `docs:`, `style:`, `refactor:`, `perf:`, `test:`, and others.
5. footers other than BREAKING CHANGE: <description> may be provided and follow a convention similar to git trailer format.

Additional types are not mandated by the Conventional Commits specification, and have no implicit effect in Semantic Versioning (unless they include a BREAKING CHANGE). A scope may be provided to a commit’s type, to provide additional contextual information and is contained within parenthesis, e.g., `feat(parser): add ability to parse arrays`.

## Commit message examples

**Description and breaking change footer**
Output:
```
feat: allow provided config object to extend other configs

BREAKING CHANGE: `extends` key in config file is now used for extending other config files
```

**With ! to draw attention to breaking change**
Output:
```
feat!: send an email to the customer when a product is shipped
```

**Scope and ! to draw attention to breaking change**
Output:
```
feat(api)!: send an email to the customer when a product is shipped
```

**With both ! and BREAKING CHANGE footer**
Output:
```
feat!: drop support for Node 6

BREAKING CHANGE: use JavaScript features not available in Node 6.
```

**No body**
Output:
```
docs: correct spelling of CHANGELOG
```

**With scope**
Output:
```
feat(lang): add Polish language
```

**Multi-paragraph body and multiple footers**
Output:
```
fix: prevent racing of requests

Introduce a request id and a reference to latest request. Dismiss
incoming responses other than from latest request.

Remove timeouts which were used to mitigate the racing issue but are
obsolete now.

Reviewed-by: Z
Refs: #123
```

## Validate result

To validate the commit message use:
```python
import re

COMMIT_RE = re.compile(
    r"^(?P<type>[a-zA-Z]+)"               # type: feat, fix, docs...
    r"(?:\((?P<scope>[^()\r\n]+)\))?"     # optional (scope)
    r"(?P<breaking>!)?"                   # optional ! for breaking change
    r": (?P<description>\S[^\r\n]*)"      # ": " + description
    r"(?:\r?\n\r?\n(?P<rest>[\s\S]*\S))?" # optional blank line + body/footers
    r"\s*$"
)

# Footer: "Token: value" or "Token #value"; token uses '-' instead of spaces,
# except the special "BREAKING CHANGE" / "BREAKING-CHANGE".
FOOTER_RE = re.compile(
    r"^(?P<token>BREAKING[ -]CHANGE|[\w-]+)(?:: | #)(?P<value>.+)$"
)

def validate_commit(message: str) -> dict | None:
    """Return the parsed parts if `message` follows the conventional commit
    structure, otherwise None."""
    match = COMMIT_RE.match(message)
    if not match:
        return None

    result = {
        "type": match["type"],
        "scope": match["scope"],
        "description": match["description"].strip(),
        "body": None,
        "footers": {},
        "breaking": bool(match["breaking"]),
    }

    if match["rest"]:
        paragraphs = re.split(r"\r?\n\s*\r?\n", match["rest"])
        last_lines = paragraphs[-1].splitlines()
        # The last paragraph is the footer block if its first line is a footer.
        if FOOTER_RE.match(last_lines[0]):
            paragraphs.pop()
            key = None
            for line in last_lines:
                footer = FOOTER_RE.match(line)
                if footer:
                    key = footer["token"]
                    result["footers"][key] = footer["value"]
                else:  # continuation of a multi-line footer value
                    result["footers"][key] += "\n" + line
        if paragraphs:
            result["body"] = "\n\n".join(paragraphs)

    if any(k.startswith("BREAKING") for k in result["footers"]):
        result["breaking"] = True

    return result

def is_valid_commit(message: str) -> bool:
    return validate_commit(message) is not None
```

