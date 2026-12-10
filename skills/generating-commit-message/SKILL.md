---
name: generating-commit-message
description: Generates Conventional Commits messages from staged git changes. Use whenever the user asks to commit, or to write, draft, fix, or check a commit message, and before every `git commit`.
model: haiku
effort: medium
---

# Generating commit message 

## Workflow

1. Run `git diff --staged`. If it is empty, tell the user nothing is staged and stop. Do not stage files yourself.
2. If the diff mixes unrelated changes (e.g. a bug fix and a new feature), propose splitting it into separate commits, with a validated message for each, and stop without committing.
3. Write the message following the rules below.
4. Validate the exact text of every message you will show or commit, including alternatives and split proposals. Always run the script; checking the rules by hand does not count. Run it as a single command, without `cd` or anything after the heredoc:
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/validate_commit.py" <<'EOF'
   <message>
   EOF
   ```
   If it fails, fix the reported error and validate again. Repeat until it passes. If the script cannot run, tell the user and do not commit.

   If the user or the repo calls for a style the script rejects (gitmoji, another language), do not commit in that style. Show a validated alternative and ask.
5. Show the message to the user. If your reply suggests any other message, validate it first. Run `git commit` only if the user asked you to commit, using the validated text unchanged.

## Rules

- Follow the Conventional Commits specification. Write in English, in the imperative mood: "add", not "added" or "adds".
- Keep the header at 72 characters or fewer, lowercase after the colon, with no trailing period.
- Use the scope for the main module or directory touched. Omit it when the change spans unrelated areas.
- Add a body only when the reason for the change is not obvious from the header. Explain why, not what. Take the reason from the diff or the user; if neither gives it, leave the body out. Wrap lines at 72 characters.
- For breaking changes, add `!` after the type or scope and a `BREAKING CHANGE:` footer that says how to migrate.
- Put issue references in footers: `Refs: #123`, `Closes: #45`.

## Examples

**Input:** diff adds a `--json` flag to the `export` command in `src/cli/export.ts`.

```
feat(cli): add --json flag to export command
```

**Input:** diff wraps a null check around `user.profile` in `src/auth/session.ts`. The user says SSO accounts have no profile row and that this closes #210.

```
fix(auth): handle users without a profile on login

Accounts created through SSO have no profile row, so reading
user.profile.locale crashed the session handler.

Closes: #210
```

**Input:** diff renames the `timeout` config key to `timeoutMs` and removes the old key.

```
refactor(config)!: rename timeout to timeoutMs

BREAKING CHANGE: replace `timeout` with `timeoutMs` in config files.
The value is now read as milliseconds instead of seconds.
```
