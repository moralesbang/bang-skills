---
name: commit-planning
description: Plan atomic Conventional Commits from a set of changes. Use for a new commit, reword, amend, squash, split, or commit message review.
---

# Commit planning

Represent the resulting changes as an ordered plan of Conventional Commits. The caller owns the Git operation; this skill returns the plan.

## Plan

1. Inspect the changes the caller wants represented. For reword, inspect the existing commit; for amend or squash, consider the combined result. Include staged, unstaged, or committed changes as relevant to the request.
2. Group changes by intent. Prefer one commit per cohesive purpose that can be reviewed or reverted independently. Account for dependencies and keep each intermediate commit consistent. Use diff size only as a signal to inspect cohesion, never as the splitting rule.
3. Order the groups so prerequisites come first. Assign each group a Conventional Commits type and a scope when one module or area clearly owns it.
4. Write a message for each group. Run `scripts/validate_commit.py`, resolved relative to this `SKILL.md`, with the exact message on stdin. Correct any reported errors before returning the plan.
5. Return a plain YAML document whose first line is `commits:`. List commits in proposed order. Describe each change precisely enough to identify it when multiple groups touch the same file. For a single message, return one commit.

```yaml
commits:
  - changes:
      - "src/auth/session.ts: profile guard in login handler"
    message: |-
      fix(auth): handle users without a profile on login

      SSO accounts can lack a profile row, which caused login to fail.
```

## Message rules

- Write in English and use an imperative description. Keep the header at 72 characters or fewer, lowercase after the colon, with no trailing period.
- Add a body only when the reason is supported by the changes or the user's context and is not clear from the header. Explain why and wrap lines at 72 characters.
- For a breaking change, add `!` to the header and a `BREAKING CHANGE:` footer with migration guidance.
- Put known issue references in footers, such as `Refs: #123` or `Closes: #45`.
