---
name: planning-commits
description: Plans how changes divide into atomic commits and writes their Conventional Commits messages, without running anything that alters the repository. Use instead of running git commit, amend, reset, or rebase, whenever the user wants work committed, a change added to the last commit, a commit that does too much broken up, commits squashed or reworded, a branch's history tidied before a pull request, or a commit message written or checked, even if they only say "commit this", "commitea esto", "split it", or "wrap this up in git".
model: haiku
disallowed-tools: Edit Write NotebookEdit Bash(git add *) Bash(git am *) Bash(git apply *) Bash(git checkout *) Bash(git cherry-pick *) Bash(git clean *) Bash(git commit *) Bash(git filter-branch *) Bash(git hash-object *) Bash(git merge *) Bash(git mv *) Bash(git push *) Bash(git rebase *) Bash(git reset *) Bash(git restore *) Bash(git revert *) Bash(git rm *) Bash(git stash *) Bash(git switch *) Bash(git tag *) Bash(git update-index *) Bash(git update-ref *)
---

# Planning commits

Reply with a commit plan: how many commits, in what order, what goes in each, and each message. The plan is the whole job. The user reviews it before anything is committed, which is why they use this skill. Even when the request says "commit", "amend", or "squash", it asks for the plan: run only git commands that read, and leave staging, commits, branches, and files as they are. Don't list commands or offer to run the plan.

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

- **Amend**: if the last commit is already pushed, plan a new commit instead, with a warning that amending needs a force push. If it is local but has another purpose, also plan a new commit. Otherwise give the amended commit and its message.
- **Squash**: work-in-progress commits and the fixes to them become one commit per purpose. An unrelated commit stays separate, so the result can be more than one.
- **Split**: the same grouping, applied to the commit's diff.
- **Reword**: one message for the commit as it stands.
- **Review**: check every claim in the message against the diff, since a tidy message can still be false. The user asked about the message, so keep the commit whole: if it has several purposes, mention it as one of the problems and leave the split for when they ask.

For a reword, squash, or split of pushed commits, give the plan after a warning that it needs a force push and affects whoever has them.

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

### 4. Write the reply

Choose the shape below by request, then run the final check.

## Reply shapes

The user wants to scan the reply and copy the messages, so it holds only what the shape shows. All of it is in English, even when the user writes in another language.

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

Check the commits, and fix whatever fails:

- Every hunk is in exactly one commit, or left out on purpose.
- Nothing in a commit could be reverted without the rest. A subject that needs "and" is a sign of two commits. (A reword or review keeps the commit whole.)
- Each commit works with only the earlier ones applied.
- Somebody said each reason, or the code shows the defect. If not, delete it.

Then delete from the reply:

- How to stage, split hunks, or run anything.
- Alternatives, such as when to add or drop the `!`. Decide, and let the user object.
- Statements that there is nothing to report: nothing left out, not pushed, independent commits.
- Explanations after `Reason unknown`, and offers or questions at the end.
