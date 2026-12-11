# Optimizing triggers

The `name` and `description` decide whether Claude loads a skill. This process tests and rewrites the description. It needs the `claude` CLI, on macOS or Linux; elsewhere, revise the description by hand against the same queries.

## Contents

- How triggering works
- 1. Write trigger queries
- 2. Review them with the user
- 3. Run the optimization loop
- 4. Apply the result

## How triggering works

Claude sees each skill's name and description and loads one when the task looks hard enough to need it. It handles simple one-step requests ("read this PDF") directly, whatever the description says. So test with substantial requests; trivial ones fail regardless.

## 1. Write trigger queries

Write about 20, half that should trigger and half that shouldn't:

```json
[
  {"query": "the user prompt", "should_trigger": true},
  {"query": "another prompt", "should_trigger": false}
]
```

Make them sound like real users: file paths, column names, job context, a bit of backstory, uneven length, some lowercase, abbreviations, and typos.

- Weak: `"Format this data"`
- Strong: `"ok so my boss sent me 'Q4 sales final FINAL v2.xlsx' (its in downloads) and wants a column with profit margin as a %. revenue is col C, costs col D i think"`

**Should trigger (8-10):** different phrasings of the same need, formal and casual; cases that never name the skill or file type; unusual uses; cases where another skill competes and this one should win.

**Should not trigger (8-10):** near misses that share vocabulary but need something else. "Write a fibonacci function" tests nothing for a PDF skill; "summarize the pdf spec RFC for my blog" might.

## 2. Review them with the user

Bad queries produce bad descriptions, so have the user check them:

1. Read `assets/eval_review.html`.
2. Replace `__EVAL_DATA_PLACEHOLDER__` with the JSON array (unquoted: it is a JavaScript value), `__SKILL_NAME_PLACEHOLDER__` with the name, and `__SKILL_DESCRIPTION_PLACEHOLDER__` with the description.
3. Write the result to a temporary file and `open` it.
4. The user edits and clicks "Export Eval Set", which saves `~/Downloads/eval_set.json`. Take the newest if there are several, such as `eval_set (1).json`.

## 3. Run the optimization loop

Tell the user it will take a while, then run it in the background from the user's project, checking in with progress:

```bash
python3 <this-skill>/scripts/run_loop.py \
  --eval-set <trigger-queries.json> \
  --skill-path <path-to-skill> \
  --model <model-id-of-this-session> \
  --max-iterations 5 \
  --verbose
```

Use this session's model ID so the test matches what the user experiences. Two things turn good descriptions into misses:

- **Competing skills.** Claude may pick an installed skill, such as another copy of this one, over the candidate. Run once with `--setting-sources project`, which hides the user's skills and plugins, then once without it. A gap between the two means competition, which rewriting alone may not fix.
- **Missing files.** The test scores Claude's first action. A query naming a file sends Claude to look for it first, so paste the content into the query instead.

The loop splits the queries 60/40 into train and test sets, runs each query three times, asks Claude to rewrite the description from the train failures, and repeats up to five times. It opens an HTML report and prints JSON whose `best_description` was chosen by **test** score, to avoid overfitting. Queries run in the nearest parent folder with `.claude/`; pass `--project-root` to choose another.

Single steps, when you don't want the loop:

- `scripts/run_eval.py`: score one description
- `scripts/improve_description.py`: propose one rewrite from those scores
- `scripts/generate_report.py`: rebuild the HTML report from the loop's JSON

## 4. Apply the result

Check `best_description` against the description rules (third person, what and when, under 1024 characters), put it in the frontmatter, lint, and show the user before, after, and scores.
