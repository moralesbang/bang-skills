# Improving skills

## Contents

- How to think about improvements
- The iteration loop
- Two Claudes
- Watching how Claude navigates
- Team feedback
- Blind comparison

## How to think about improvements

1. **Generalize.** You iterate on a few evals because it is fast, but the skill must serve prompts nobody has tried. Resist narrow patches and rigid rules for one stubborn case; try a different metaphor or way of working instead. It is cheap to try.
2. **Keep it lean.** Read the transcripts, not only the outputs. If the skill sends Claude on unproductive detours, remove the part that causes them.
3. **Explain why.** Work out what the user meant, even from terse feedback, and put that understanding into the instructions. Reasons travel further than capital letters.
4. **Bundle repeated work.** If several runs wrote a similar helper script, write it once into `scripts/`.

This thinking is where the quality comes from. Draft the revision, then reread it as a stranger.

## The iteration loop

1. Revise and lint the skill.
2. Rerun every eval, baselines included, into `iteration-<N+1>/`. For a new skill the baseline is always no skill. For an existing one, choose between the original version and the previous iteration.
3. Open the viewer with `--previous-workspace`.
4. Wait for the user's review.
5. Read the feedback and repeat.

Stop when the user is happy, feedback is empty, or progress stalls.

## Two Claudes

You are the author; a **fresh** instance with the skill loaded is the user. You know too much to test your own writing.

1. Give the fresh instance real tasks close to, but not the same as, the ones the skill was built from. Give no hints.
2. Note where it struggles, succeeds, or surprises you. Be specific: "The regional report included test accounts, though the skill says to filter them."
3. Decide why. A rule was present but missed? Move it up, or restructure that step. Explained but ignored? Strengthen the wording ("MUST filter"). Absent? Add it.
4. Review your own revision for explanations Claude doesn't need and for content that belongs in its own file.
5. Retest on similar requests, and keep going as real use brings new cases.

The user supplies domain knowledge, you supply the writing, and the fresh instance shows the gaps. Trust what it did over what you assumed.

## Watching how Claude navigates

| In the transcript | It suggests |
|---|---|
| Files read in an unexpected order | The structure isn't intuitive; reorganize it |
| A reference not followed | Make the link more explicit or prominent |
| The same file read again and again | Move that content into SKILL.md |
| A file never read | Remove it, or signal it better |
| The skill never loaded | Fix `name` and `description` first |

## Team feedback

When others will use the skill, share it, watch them use it, and ask: Does it activate when expected? Are the instructions clear? What is missing? Their answers show the gaps in your own usage.

## Blind comparison

For a rigorous answer to "is the new version actually better?". Optional, needs subagents, and usually unnecessary next to human review.

1. Give two outputs to an independent subagent following `agents/comparator.md`, labeled A and B, without saying which skill made which.
2. Have another subagent follow `agents/analyzer.md` to explain why the winner won.

Result formats (`comparison.json`, `analysis.json`) and version history (`history.json`) are in `references/schemas.md`.
