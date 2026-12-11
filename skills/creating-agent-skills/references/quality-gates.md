# Quality gates

Both gates live in `<workspace>/gates.json`, created by `quality_gate.py start`. Each item holds the question it asks, a `status`, and `evidence`.

| Status | Meaning | Evidence |
|---|---|---|
| `pending` | Not judged yet; blocks the gate | |
| `pass` | Meets the item | What shows it: a file and section, a run, the user's words |
| `fail` | Doesn't; blocks the gate | What to fix |
| `waived` | The user chose to skip it | What the user said |
| `na` | Cannot apply, such as script items in a skill without scripts | Why |

Only the user can waive. Not having run something is `pending`, not `na`.

The lint covers the mechanical rules (metadata limits, body length, broken and nested links, contents lists, path style, undeclared packages), so the items here are the ones that need judgment.

## Judging the harder items

**D3, gaps.** Each planned section should answer a failure or missing fact seen in a run without the skill. Cut sections that don't.

**D6, freedom.** For each step ask what happens if Claude improvises. Data loss or a wrong result means low freedom; a different but fine result means high.

**R2, conciseness.** Read paragraph by paragraph, and delete whatever Claude would do anyway.

**R4, disclosure.** For each link, check that SKILL.md says when to follow it. For each reference, check that some eval run read it; if none did, improve the pointer or drop the file.

**R9, loops.** Find the step where a silent mistake costs most. It needs a check with a defined way back.

**T1, evals.** Compare with the baseline. A skill that doesn't beat it has not earned its tokens.

**T2, models.** On Haiku, look for missing guidance; on Sonnet, for unclear or wasteful steps; on Opus, for over-explanation. List each model actually run.

**T3, real use.** A fresh instance, a real task, no hints from you. Watch what it reads and in what order.
