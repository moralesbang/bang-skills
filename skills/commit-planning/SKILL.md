---
name: commit-planning
description: Plans how to commit changes as atomic Conventional Commits and carries the plan out. Use whenever changes need committing, or existing commits need amending, rewording, squashing, or splitting, even if the user only says "commit this" or "commitea esto". Also use whenever any task needs a commit message written or reviewed, so that messages stay consistent.
model: sonnet
---

# Commit planning

Make a commit plan (how many commits, in what order, what goes in each, and each message), then carry it out. Trust the plan: the user relies on it and doesn't review it first, so never ask for confirmation.

When the request is only for a plan, a message, or a message review, reply with that and leave the repository as it is.

Never push unless the user asked for it.

## Workflow

### 1. Read the changes

| Request | Read |
|---|---|
| New commits | `git status -uall`, `git diff HEAD`, every untracked file |
| Amend | The same, plus `git show HEAD` |
| Reword, review a message, split | `git show <commit>` |
| Squash | `git log -p --reverse <base>..HEAD`; the base is usually `main` |

Always add `git log --oneline -15`, to follow the repository's scopes. When a request changes existing commits, also run `git branch -r --contains <oldest commit affected>`: any output means it is already pushed.

### 2. Group by purpose

List each changed hunk with its purpose, then make one commit per purpose. A file is not a unit: hunks of one file often belong to different commits.

Two purposes are separate when someone could want to revert one and keep the other. What a change needs in order to work or be understood goes with it: its tests, docs, dependency, configuration, migration, and callers. So one purpose across ten files is one commit.

Put a commit after those it depends on, so that the project works at every step.

Leave out debug leftovers, secrets, and generated files, and say so in the plan.

Then, by request:

- **Amend**: if the last commit is already pushed, make a new commit instead, with a warning that amending needs a force push. If it is local but has another purpose, also plan a new commit. Otherwise give the amended commit and its message.
- **Squash**: work-in-progress commits and the fixes to them become one commit per purpose. An unrelated commit stays separate, so the result can be more than one.
- **Split**: the same grouping, applied to the commit's diff.
- **Reword**: one message for the commit as it stands.
- **Review**: check every claim in the message against the diff, since a tidy message can still be false. The user asked about the message, so keep the commit whole: if it has several purposes, mention it as one of the problems and leave the split for when they ask.

For a reword, squash, or split of pushed commits, rewrite them locally and warn in the reply that publishing them needs a force push and affects whoever has them.

### 3. Write the messages

Use this form, in English:

```
type(scope): imperative summary in lowercase, no final period, 72 characters at most

Body, only to give the reason, wrapped at 72 characters.

BREAKING CHANGE: what stops working and what to do instead
```

**Type** follows what the diff does, not what the author calls it. `refactor` means behavior is identical: a changed default, a new error, or a different result makes it `feat` or `fix`. If callers outside the repository can break, add `!` before the colon, as in `feat(api)!:`, and the `BREAKING CHANGE` footer. Renaming an internal function and updating its callers breaks nobody.

**Reason.** A diff shows what changed and seldom why. Take the reason from what the user said, the code's comments, or the existing commits. If none gives it, write no body and list the commit under "Reason unknown". Guessing sounds right and misleads whoever reads the history later: for a new cache, "to reduce database load" is a guess unless somebody said it. The same goes for benefits such as "for clarity" or "to improve performance". A defect visible in the code is not a guess: "Division failed when the list was empty".

Add no `Co-Authored-By` or other attribution lines; they are not part of the plan.

### 4. Check the plan

Check the commits, and fix whatever fails:

- Every hunk is in exactly one commit, or left out on purpose.
- Nothing in a commit could be reverted without the rest. A subject that needs "and" is a sign of two commits. (A reword or review keeps the commit whole.)
- Each commit works with only the earlier ones applied.
- Somebody said each reason, or the code shows the defect. If not, delete it.

### 5. Carry it out

Start at once, with no summary or question first. Stage only what each commit includes, use the planned messages exactly, and leave the files left out uncommitted. If a hook or command fails, fix the cause only if it is in the changes themselves; otherwise stop and report the error. Never bypass a hook.

Before rewriting commits that other commits sit on, note the current `HEAD`, so that you can return to it if the rewrite fails.

### 6. Write the reply

Choose the shape below by request. It reports the commits made or, when the request was only for a plan, the commits proposed.

## Reply shapes

The user wants to scan the reply, so it holds only what the shape shows. All of it is in English, even when the user writes in another language.

### Plan: new commits, amend, squash, split

````markdown
**2 commits**

**1.**
```
fix(uploads): reject files over 10 MB

The proxy drops larger requests, so users saw a blank page.
```
Includes: `uploads/views.py` (`validate`), `tests/test_views.py` (`test_too_large`)

**2.**
```
feat(uploads): show upload progress
```
Includes: `uploads/views.py` (`progress`), `static/progress.js`

Left out: `print` in `uploads/views.py:40`
Reason unknown: 2
````

- Name the function or section when only part of a file goes in. For a squash, name the original commits instead.
- If the order matters or a separation would surprise the user, add one short line under that commit: `Note: after 1, whose size check it uses`.
- If the commits affected are pushed, begin with `**Warning:**` and one sentence.

### Reword

The message in a code block is the whole reply. Add a line under it only for `Reason unknown` or `Mixes several purposes`.

### Review

A verdict, at most four problems of about 15 words with the false claims first, and one corrected message. If nothing is wrong, the verdict is enough.

````markdown
**Not accurate: it promises something the diff doesn't do.**

- "speeds up uploads": nothing in the diff does that.
- `chore`: it rejects files it used to accept, so it is a `fix`.
- Mixes two purposes: the limit and the field name.

```
fix(uploads): reject files over 10 MB and rename the size field
```
Reason unknown
````

## Final check

Delete from the reply:

- How you staged, split hunks, or ran anything.
- Alternatives, such as when to add or drop the `!`. Decide, and let the user object.
- Statements that there is nothing to report: nothing left out, not pushed, independent commits.
- Explanations after `Reason unknown`, and offers or questions at the end.
