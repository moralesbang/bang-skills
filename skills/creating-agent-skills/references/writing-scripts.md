# Writing scripts and using tools

For skills that bundle code, need packages, or call MCP tools.

## Contents

- When to bundle a script
- Solve, don't defer
- Run or read
- Plan, validate, execute
- Visual inputs
- Dependencies
- MCP tools
- How the runtime sees the skill

## When to bundle a script

Bundle one for any deterministic or repeated operation, even if Claude could write it: it is more reliable, costs no context, takes no time to generate, and behaves the same every run. If several eval runs wrote the same helper, bundle that helper.

## Solve, don't defer

Handle the errors you can predict instead of leaving a traceback for Claude to puzzle over. Recover when there is a sensible recovery; otherwise exit with a message that says what to do.

```python
def load_rates(path):
    """Load exchange rates, falling back to the bundled defaults."""
    try:
        return json.loads(Path(path).read_text())
    except FileNotFoundError:
        print(f"{path} not found; using assets/default_rates.json")
        return json.loads(DEFAULT_RATES.read_text())
    except json.JSONDecodeError as e:
        sys.exit(f"{path} is not valid JSON (line {e.lineno}). Export it again from the ledger.")
```

Justify every constant. If you can't say why a value was chosen, Claude can't tell whether to change it:

```python
# The ledger API rate-limits at 60 requests per minute
REQUEST_INTERVAL = 1.0
```

Document each script: a docstring, its usage line, and its output format.

## Run or read

Say which one you mean, because the cost differs:

- Run (the usual case): "Run `scripts/analyze_form.py form.pdf` to extract the fields." Only its output enters context.
- Read: "See `scripts/analyze_form.py` for the extraction algorithm."

Show the command and what it prints:

````markdown
```bash
python3 scripts/check_overlaps.py fields.json
# Prints "OK" or lists the conflicting fields
```
````

## Plan, validate, execute

For batch edits, destructive changes, complex rules, or high stakes: analyze, **write a plan file**, **validate it with a script**, execute, verify. Claude can revise the plan freely before anything is touched.

Example: to update 50 form fields from a spreadsheet, first write `changes.json`, then check it for unknown fields, conflicts, and missing required values.

Make the validator verbose, so each message leads to its fix:

```
Field 'signature_date' not found. Available: customer_name, order_total, date_signed
```

## Visual inputs

When an input can be rendered as an image, have Claude look at it. Bundle the conversion script ("Run `scripts/pdf_to_images.py form.pdf`, then inspect each page") and let vision find layouts and field positions.

## Dependencies

- List every required package in SKILL.md with its install command. Never assume one is present: "Install `pypdf` (`pip install pypdf`), then..."
- Check that it is available on each target platform. Claude.ai can install from npm and PyPI and pull from GitHub. The Claude API has no network and no runtime installs, so only preinstalled packages work; check them in the code execution tool documentation.
- Prefer the standard library when it is enough.

## MCP tools

Use fully qualified names, `ServerName:tool_name`, such as `BigQuery:bigquery_schema`. A bare tool name can fail when several servers are connected.

## How the runtime sees the skill

Claude navigates the skill as a filesystem: metadata is preloaded, SKILL.md and references are read on demand, scripts run through bash without being loaded. So paths and file names are part of the interface. Test them: give a fresh Claude a real request and watch whether it finds the right file.
