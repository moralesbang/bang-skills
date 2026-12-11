# Platform differences

The flow stays the same everywhere: find gaps, draft, test, review, improve. These are the changes.

## Contents

- Claude.ai, or any host without subagents
- Cowork
- Updating an installed skill
- Runtime limits of the skill you are writing

## Claude.ai, or any host without subagents

- **Runs**: one at a time. Read the skill and do each eval yourself. You wrote it, so this is a sanity check rather than a test; the user's review makes up for it.
- **Baselines, benchmarks, and blind comparison**: skip them; they mean little without independent runs. In `gates.json`, mark those items `na` with that reason.
- **Review**: without a browser, show each prompt and output in the conversation, save files where the user can download them, and ask: "How does this look? Anything you'd change?"
- **Trigger optimization**: skip it; it needs the `claude` CLI.
- **Iterations and packaging**: work as usual.

## Cowork

- Subagents work, so the whole flow does. If runs time out, do them in series.
- There is no display: pass `--static <output.html>` to the viewer and give the user a link.
- **Generate the viewer before judging outputs yourself.** This step tends to get skipped here, so add "Create evals JSON and run `eval-viewer/generate_review.py` so human can review test cases" to the task list.
- The submit button downloads `feedback.json`; you may need to request access to read it.
- Leave trigger optimization until the user agrees the skill is done. It works here because it uses `claude -p`.

## Updating an installed skill

- **Keep the name**, both the folder and the frontmatter: `research-helper.skill`, not `research-helper-v2`.
- **Copy it somewhere writable first**; the installed path may be read-only. Edit and package from the copy.
- When packaging by hand, build in a temporary directory and then copy; direct writes may be refused.

## Runtime limits of the skill you are writing

| Platform | Network | Installing packages |
|---|---|---|
| Claude.ai | Yes | npm, PyPI, GitHub |
| Claude API | None | None: preinstalled packages only |
| Claude Code | The user's machine | The user's machine |
