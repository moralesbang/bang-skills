# Writing skills

## Contents

- Conciseness
- Degrees of freedom
- Frontmatter: name and description
- File layout and progressive disclosure
- Workflows and feedback loops
- Output templates, examples, and decision points
- Content rules
- Voice

## Conciseness

A skill shares the context window with the system prompt, the conversation, other skills' metadata, and the request. The metadata of every skill loads at startup; SKILL.md loads when the skill triggers; other files load when read.

Assume Claude is already very capable, and already knows how to lay out a skill. Keep a paragraph only if it carries something Claude lacks: house rules, schemas, hard-won gotchas, the user's preferences. Ask of each one: does Claude need this explained, and is it worth its tokens?

Wordy:

```markdown
CSV stands for comma-separated values, a common way to store tables. There are
many libraries that read CSV files. We recommend pandas because it is popular...
```

Concise:

```markdown
Load with `pandas.read_csv(path, dtype=str)`. Account IDs have leading zeros.
```

## Degrees of freedom

Match how specific the instructions are to how fragile the task is. On a narrow bridge, give exact steps; in an open field, give a direction.

| Freedom | Form | Use when | Example |
|---|---|---|---|
| High | Prose guidance | Many approaches work and context decides | Code review: what to look for |
| Medium | Template, pseudocode, or a script with parameters | One pattern is preferred and some variation is fine | `build_report(data, format="markdown", charts=True)` |
| Low | One exact command, few or no parameters | The operation is fragile, must be consistent, or has a fixed order | "Run exactly `python3 scripts/migrate.py --verify --backup`. Add no flags." |

## Frontmatter

### name

- At most 64 characters; lowercase letters, digits, and hyphens; no XML tags
- Must not contain `anthropic` or `claude`
- Prefer the gerund form: `processing-invoices`, `testing-migrations`. Noun phrases (`invoice-processing`) and verbs (`process-invoices`) are acceptable.
- Follow the pattern the user's other skills use
- Avoid vague names (`helper`, `utils`, `tools`) and generic ones (`documents`, `data`, `files`)
- When updating an existing skill, keep its name

### description

The description decides whether Claude picks this skill out of a hundred or more, so it carries everything about *when* to use the skill. The body holds only *how*.

- Non-empty, at most 1024 characters, no XML tags or angle brackets
- Say what the skill does **and** when to use it
- Third person: it is injected into the system prompt, where a mixed point of view hurts discovery. Open with a verb ("Generates release notes...") and never with "I can help you" or "You can use this".
- Name the specific terms users type: file types, tools, task names
- Lean slightly pushy, because an unused skill is worthless. Cover requests that need the skill without naming it.

```yaml
# Vague
description: Helps with invoices

# Specific
description: Extracts line items and totals from supplier invoices (PDF or scan) into the ledger CSV. Use when the user mentions invoices, bills, receipts, or supplier payments, even if they only say "enter these in the books".
```

### Optional fields

`license`, `compatibility` (required tools; rarely needed), `allowed-tools`, `metadata`. Other keys work only in some hosts, and packaging rejects them.

## File layout and progressive disclosure

```
skill-name/
├── SKILL.md        required: overview, workflow, pointers
├── references/     docs read only when needed
├── scripts/        code that is run, not read
├── assets/         files used in the output: templates, icons, fonts
└── evals/          test cases; left out of the package
```

SKILL.md works like the table of contents of an onboarding guide. Keep its body under 500 lines, and split before reaching that.

Start with SKILL.md alone. Add files as content outgrows it, using one of these patterns:

- **Guide with references.** SKILL.md holds the quick start; each advanced feature is one link. "Form filling: read `references/forms.md`."
- **By domain.** One file per domain or variant, so a sales question never loads finance schemas: `references/sales.md`, `references/finance.md`, or `aws.md`, `gcp.md`, `azure.md`. For large files, add a search hint: `grep -i "pipeline" references/sales.md`.
- **Conditional details.** The common case is inline; the rare case is a link with its condition. "For tracked changes, read `references/redlining.md`."

Rules for references:

- **One level deep.** Link every reference file directly from SKILL.md. Claude may only preview a file reached through another file, and miss the rest.
- **State when to read it.** A bare link gets skipped. Inline whatever every run needs.
- **Contents list** at the top of any file over 100 lines, so a partial read still shows what is there.
- **Descriptive names.** `invoice_rules.md`, not `doc2.md`; folders by domain or feature, not `docs/file1.md`.
- **Forward slashes** in every path, on every platform.
- **Be generous.** Full API docs, long examples, and datasets cost nothing until read.

## Workflows and feedback loops

Break complex tasks into numbered steps. For long ones, include a checklist to copy and tick off; it stops Claude from skipping validation. This works without code too:

````markdown
Copy this checklist:

```
- [ ] 1. Read every file in `sources/`
- [ ] 2. List the themes
- [ ] 3. Check each claim against a source
- [ ] 4. Write the summary
- [ ] 5. Verify citations; if any fail, return to 3
```
````

Where quality matters, add a loop: **validate, fix, repeat, and proceed only when it passes**. The validator can be a script (`python3 scripts/validate.py out/`) or a document Claude checks its work against (`references/style-guide.md`). Say what to do on failure and which step to return to.

For batch, destructive, or high-stakes work, use plan-validate-execute, described in the scripts reference.

## Output templates, examples, and decision points

**Template.** Give one when the output has a shape, and say how strict it is. Strict, for data formats: "Use exactly this structure." Flexible: "A sensible default; adapt the sections to what you find."

**Examples.** When quality depends on style or level of detail, show input/output pairs. They teach more than descriptions do:

```markdown
Input: Added login with JWT tokens
Output: feat(auth): add JWT login
```

Use concrete examples, never abstract placeholders.

**Decision points.** Route explicitly:

```markdown
1. Creating a document? Follow "Create" below.
   Editing one? Follow "Edit" below.
```

When branches grow long, give each its own file and tell Claude which to read.

## Content rules

- **One default.** Offer a single recommended approach plus an escape hatch: "Use pdfplumber. For scans, use pytesseract instead." A menu of libraries only confuses.
- **One term per concept.** Pick "field" or "box", "extract" or "pull", and keep it throughout.
- **Nothing that expires.** Replace "before August, use the old API" with the current method, and move history under an "Old patterns" heading, collapsed in `<details>`.

## Voice

Use the imperative. Explain *why* a rule matters; Claude generalizes from reasons better than from capitals. ALWAYS and NEVER in capitals are a yellow flag: try the reason first, and strengthen the wording only when testing shows the rule being ignored.

Write for the thousand prompts you haven't seen, not the three you tested.
