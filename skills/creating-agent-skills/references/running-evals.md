# Running evals

One continuous sequence; carry it through to the user's review.

## Contents

- Workspace layout
- 1. Launch all runs together
- 2. Draft assertions while runs are in progress
- 3. Capture timing as runs finish
- 4. Grade, aggregate, and open the viewer
- 5. Read the feedback
- Testing on several models

## Workspace layout

```
<skill-name>-workspace/            sibling of the skill folder
├── gates.json
├── skill-snapshot/                original version, when improving a skill
└── iteration-1/
    ├── eval-1-short-name/         "eval-" + id + descriptive name
    │   ├── eval_metadata.json
    │   ├── with_skill/run-1/      outputs/, transcript.md, grading.json, timing.json
    │   └── without_skill/run-1/   or old_skill/, when improving a skill
    ├── benchmark.json
    └── feedback.json
```

The scripts find runs by these names, so keep the `eval-` and `run-` prefixes. Create directories as you go.

## 1. Launch all runs together

For each eval, launch the with-skill run **and** its baseline in the same turn. Started together they finish together and their timings compare fairly. When variance matters, use three runs per configuration (`run-1` to `run-3`).

Prompt for each with-skill subagent:

```
Execute this task:
- Skill path: <path-to-skill>
- Task: <eval prompt>
- Input files: <eval files, or "none">
- Save outputs to: <workspace>/iteration-<N>/eval-<id>-<name>/with_skill/run-1/outputs/
- Outputs to save: <what the user cares about, such as "the .docx file">
- Save a transcript of your steps to: <same run directory>/transcript.md
```

The baseline gets the same prompt, except:

- **New skill**: no skill path; save under `without_skill/`.
- **Existing skill**: the original version. Before editing anything, snapshot it with `cp -r <skill-path> <workspace>/skill-snapshot/`, point the baseline at the snapshot, and save under `old_skill/`.

Write an `eval_metadata.json` in every eval directory of every iteration; they don't carry over:

```json
{"eval_id": 1, "eval_name": "short-name", "prompt": "The task prompt", "assertions": []}
```

## 2. Draft assertions while runs are in progress

Draft assertions for each eval, or review the existing ones, and explain to the user what each checks. A good assertion is objectively verifiable, reads clearly on its own in the viewer, and fails when the work is wrong. Leave subjective qualities to human review instead of forcing assertions onto them.

Save them to `eval_metadata.json` and `evals/evals.json`. Tell the user what they are about to see in the viewer.

## 3. Capture timing as runs finish

Each subagent's completion notice carries `total_tokens` and `duration_ms`. Save them to the run's `timing.json` right away, since they are stored nowhere else:

```json
{"total_tokens": 84852, "duration_ms": 23332, "total_duration_seconds": 23.3}
```

## 4. Grade, aggregate, and open the viewer

**Grade.** For each run, have a subagent follow `agents/grader.md` (or grade inline) and save `grading.json` in the run directory. Its `expectations` entries must use the fields `text`, `passed`, and `evidence`; the viewer reads those names. Check programmatic assertions with a script, which is faster and reusable.

**Aggregate.**

```bash
python3 <this-skill>/scripts/aggregate_benchmark.py <workspace>/iteration-N \
  --skill-name <name> --model <model-id>
```

This writes `benchmark.json` and `benchmark.md` with pass rate, time, and tokens per configuration (mean ± stddev) and the delta. If you write `benchmark.json` by hand, follow `references/schemas.md` and list each with-skill run before its baseline.

**Analyze.** Following "Analyzing Benchmark Results" in `agents/analyzer.md`, look for what averages hide: assertions that pass with or without the skill, flaky evals, time and token costs. Add the observations to `notes` in `benchmark.json`.

**Open the viewer.** Always use this script rather than writing HTML:

```bash
nohup python3 <this-skill>/eval-viewer/generate_review.py <workspace>/iteration-N \
  --skill-name "<name>" \
  --benchmark <workspace>/iteration-N/benchmark.json \
  > /dev/null 2>&1 &
VIEWER_PID=$!
```

- From iteration 2, add `--previous-workspace <workspace>/iteration-<N-1>`.
- Without a display, use `--static <output.html>` to write a standalone page. Its submit button downloads `feedback.json`; copy that into the iteration directory.

Tell the user something like: "I've opened the results in your browser. 'Outputs' shows each test case with a feedback box; 'Benchmark' compares the numbers. Come back here when you're done."

The Outputs tab shows the prompt, the output files, the previous output and feedback (from iteration 2), collapsed grades, and an auto-saving feedback box. The Benchmark tab shows the summary, per-eval breakdowns, and notes. Arrow keys navigate; "Submit All Reviews" saves `feedback.json`.

## 5. Read the feedback

When the user is done, read `feedback.json`:

```json
{
  "reviews": [
    {"run_id": "eval-1-short-name-with_skill-run-1", "feedback": "the chart has no axis labels", "timestamp": "..."},
    {"run_id": "eval-2-other-name-with_skill-run-1", "feedback": "", "timestamp": "..."}
  ],
  "status": "complete"
}
```

Empty feedback means the output was fine. Then stop the server: `kill $VIEWER_PID 2>/dev/null`.

## Testing on several models

A skill adds to a model, so its effect depends on the model. Run the with-skill evals once per target model, setting the model on each subagent, or with `claude -p --model <model-id>`. Give each model its own benchmark directory, `<workspace>/iteration-N-<model>/`, and aggregate each with `--model`.

| Model | Ask | If not |
|---|---|---|
| Haiku | Is there enough guidance? | Add steps or a script |
| Sonnet | Is it clear and efficient? | Tighten wording, cut detours |
| Opus | Does it avoid over-explaining? | Cut what it already knows |

Aim for one set of instructions that works on all of them.
