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

## Friday, Dec 11: to be decided

Candidates: `pr-description`, `changelog`.

## More ideas

- `skill-lint`: script that validates each `SKILL.md` frontmatter.
- `secret-guard`: scans the diff for tokens, `.env` files, and keys before a commit.
- `git-archaeology`: "why does this line exist?" using `blame` and `log -S`.
- `bug-report`: turns a symptom into an issue with reproduction steps.
- `branch-cleanup`, `conflict-resolution`, `bisect`.
- `error-messages`, `dead-code`, `todo-sweep`, `log-reading`.
- `commit-explainer`, `code-tour`, `release-notes`.
- `dotfiles`, `shell-script`, `makefile`.
- `regex`, `naming`.
