# commit-planning

A Claude Code skill that plans how to commit changes with [Conventional Commits](https://www.conventionalcommits.org) and carries the plan out: how many commits, in what order, what goes in each, and the message for each one. It covers new commits, reword, amend, squash, and splitting a commit.

It also writes or reviews a commit message whenever one is needed, so that messages stay consistent.

It doesn't ask for confirmation: Claude trusts the plan and commits. It doesn't push unless you ask.

## Install

Copy `SKILL.md` to `~/.claude/skills/commit-planning/` for every project, or to `.claude/skills/commit-planning/` for one.

## Use

Type `/commit-planning`, with or without a request, or ask in your own words:

```
/commit-planning squash my branch before the PR
```

To see the plan without committing, ask for only the plan. Replies are always in English.

## Limitations

- `model: sonnet` applies only when you type `/commit-planning`. When the skill starts by itself, it runs on the session's model.
- With `claude -p`, allow the `Skill` tool. Otherwise the skill can't start by itself.
- Squash, reword, and split rewrite commits that are already pushed, with a warning but without asking. Publishing the result needs a force push.
- It overuses the breaking-change mark (`!`), above all on internal renames and new limits.
- When nobody has said why a change was made, the message leaves the reason out and the reply lists it under "Reason unknown".
