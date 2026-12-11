# planning-commits

A Claude Code skill that turns changes into a commit plan: how many commits, in what order, what goes in each, and a [Conventional Commits](https://www.conventionalcommits.org) message for each one. It covers new commits, reword, amend, squash, splitting a commit, and reviewing a message.

It only plans. You review the plan, and then commit or ask Claude to do it.

## Install

Copy `SKILL.md` to `~/.claude/skills/planning-commits/` for every project, or to `.claude/skills/planning-commits/` for one.

## Use

Type `/planning-commits`, with or without a request, or ask in your own words:

```
/planning-commits squash my branch before the PR
```

Replies are always in English.

## Limitations

### Model

- `model: haiku` applies only when you type `/planning-commits`. When the skill starts by itself, it runs on the session's model.
- It was designed for and tested on Haiku 5.5 only. Plans from other models are untested.
- It needs Claude Code. `model` and `disallowed-tools` are not portable to other hosts.

### Starting by itself

- In tests it started in 30 of 36 requests that should start it, and in none of 27 that shouldn't. When it doesn't start, "commit this" makes a normal commit, with no plan.
- With `claude -p`, allow the `Skill` tool. Otherwise the skill can't start by itself, and Claude may commit.

### Protection against changes

- `disallowed-tools` blocks file edits and the usual Git commands that change a repository, but it is not a sandbox. It doesn't block `git branch -D`, `git -C <path> commit`, or a script that changes files.
- The block ends with your next message, so that you can then ask for the commit.

### Plans

- It overuses the breaking-change mark (`!`). Check it, above all on internal renames and new limits.
- It sometimes adds a sentence or a bullet more than it should.
- When nobody has said why a change was made, the message leaves the reason out and the plan lists it under "Reason unknown".
- Tests used small synthetic repositories. Large diffs and real projects are untested.
