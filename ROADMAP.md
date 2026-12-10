# Roadmap

One skill a day until Christmas.

## Thursday, Dec 10: `explain-visually` + global rule

Problem: the agent cites bare references (ADR1, AC2) or unexplained jargon, or describes something with many moving parts in text only, so I have to ask it to explain again.

### 1. Rule in `~/.claude/CLAUDE.md` (global, not this repo's)

About 5 lines:

- When citing a reference (ADR1, AC2), state what it says in one line next to it.
- Don't use acronyms or jargon without explaining them the first time.
- When more than 2 pieces relate to each other, show a diagram or a table.
- Questions must stand on their own: context, options, and what happens with each.
- Point to the `explain-visually` skill for longer explanations.

### 2. Skill `skills/explain-visually/SKILL.md`

- When to use a flowchart, a sequence diagram, a comparison table, or a concrete example.
- Which visual tool to use: inline widget, Mermaid, or artifact.
- Template for decision questions: "I need you to decide X. Option A does…, option B does…. I recommend A because…".
- Review with `writing-for-agents` before and after.

### Test

Ask the agent to explain something full of references and jargon, and compare its answer without the rule and with it.

Note: `pstack:bro` already restates a message in plain language, but only after you got lost. This skill aims for the first message to be clear.

## Friday, Dec 11: `polish`

Problem: before sending changes to `main` or a PR, I want the self-review pass I used to do when writing code by hand: is this good, what can be better, is anything leaking.

### Flow

1. **Scope:** only the changes: uncommitted work, or what the branch has that `main` doesn't. Never the whole repo.
2. **File type:** criteria depend on whether it's code, config, or a skill. For skills, apply `writing-for-agents`.
3. **Checks:**
   - **Cleanup:** AI slop, unnecessary comments, dead code.
   - **Simplicity:** KISS, nothing unused yet (YAGNI), no duplication.
   - **Structure:** clear responsibilities (SOLID), good names, short functions.
   - **Immutability:** avoid needless mutation; prefer `const` and read-only data.
   - **Security:** secrets, personal data in logs, unvalidated input.
   - **Validation:** run the project's linter, tests, and formatter.
4. **Behavior-preserving refactor:** run tests before and after. Anything that would change behavior is reported as a suggestion, not applied.
5. **Summary:** what changed, what was left as a suggestion, and why.

### Decision

Apply safe changes (cleanup, formatting) automatically; propose structural refactors for approval.

### Related tools

`polish` can call these as steps instead of duplicating them:

- `/simplify`: reuse and simplification, but not my criteria, security, or validation.
- `pstack:deslop`: AI slop only.
- `security-review`: a separate security pass.
- `pstack:thermo-nuclear-code-quality-review`: too heavy for small changes.

Hand off to `commit-planning` when done.

## Saturday, Dec 12: `setup-project`

Problem: projects lack a known place for decisions and docs, so knowledge ends up in code comments. `no-comments` needs a map of where each kind of knowledge lives.

- If the project has no `docs/`, create the structure: `docs/adr/` for architecture decisions, plus whatever the project needs (guides, runbooks, etc.).
- Create or update a **map**, e.g. `docs/README.md`: what kind of information goes where and how files are named.
- If `docs/` already exists, don't reorganize it: read what's there and write the map from it.
- Configure the project's linter to forbid comments. The rule depends on the language; research what exists for each.

## Sunday, Dec 13: `no-comments`

Problem: comments drift from the code. Each one should become code, a test, or a document, or be deleted.

Reads the `setup-project` map and routes each comment in the change:

| The comment… | Action |
|---|---|
| Restates what the code says | Delete it |
| Explains something a better name could say | Rename or extract a function; delete it |
| Describes a rule ("this must never be negative") | Turn it into a type, a validation, or a test |
| Explains why a decision was made | Create an ADR and register it in the map |
| Documents how to use or maintain something | Move it to the document the map points to |
| Is a `TODO` or `FIXME` | Turn it into an issue |

- Read `pstack:no-comments` first: it already hunts comments and turns rules into code. This one adds routing through the map.
- `polish` calls `no-comments` in its cleanup step instead of having its own comment rule.

## More ideas

- `pr-description`: PR title and body from commits and the diff.
- `changelog`: CHANGELOG and semver bump from Conventional Commits.
- `skill-lint`: script that validates each `SKILL.md` frontmatter.
- `secret-guard`: scans the diff for tokens, `.env` files, and keys before a commit.
- `git-archaeology`: "why does this line exist?" using `blame` and `log -S`.
- `bug-report`: turns a symptom into an issue with reproduction steps.
- `branch-cleanup`, `conflict-resolution`, `bisect`.
- `error-messages`, `dead-code`, `todo-sweep`, `log-reading`.
- `commit-explainer`, `code-tour`, `release-notes`.
- `dotfiles`, `shell-script`, `makefile`.
- `regex`, `naming`.
