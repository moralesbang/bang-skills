---
name: creating-agent-skills
description: Creates, improves, reviews, tests, and packages Agent Skills (SKILL.md files), holding them to the official authoring best practices through quality gates. Use whenever a skill is the thing being worked on, such as building one from scratch or from a conversation or repeated workflow, editing or reviewing one, running evals or comparing versions, fixing one that never fires or fires on everything, splitting a long SKILL.md, or validating, packaging, or sharing one. Load it first even for a quick fix or question about a skill, or when the user only says "save this as something reusable" and never says "skill".
license: Apache-2.0. Complete terms in LICENSE.txt. Modified from the skill-creator skill in anthropics/skills (commit c82f95b).
compatibility: Python 3.10+. Trigger optimization also needs the claude CLI.
---

# Creating agent skills

Take a skill from idea to installable package. Two quality gates hold it to the authoring best practices: the **design gate** before writing, the **release gate** before handing over.

Find where the user is and start there:

| The user has | Start at |
|---|---|
| An idea, or a conversation to capture | Step 1 |
| A draft without evals | Step 2 |
| A working skill to improve | Step 1, confirming intent from the existing files; snapshot it before any edit, as [references/running-evals.md](references/running-evals.md) explains, and use the snapshot as the baseline |
| A skill that triggers wrongly | Step 8 |
| A skill to review without editing | Lint it, read [references/writing-skills.md](references/writing-skills.md) and, if it has scripts or calls tools, [references/writing-scripts.md](references/writing-scripts.md), then report every release item it fails in [assets/gates-template.json](assets/gates-template.json), worst first |
| A finished skill to check or package | Step 9 |

On Claude.ai, in Cowork, or without subagents, read [references/platforms.md](references/platforms.md) first: several steps change.

The user sets the pace. If they want to skip evals and just iterate by feel, do that, and record the gate items they declined as `waived`.

Fill in both gates even when nobody is there to answer or runs aren't possible. An item left `pending` with the reason tells the user exactly what remains.

## Workflow

Copy this checklist and keep it current (put it in the task list if there is one):

```
Skill progress:
- [ ] 1. Capture intent
- [ ] 2. Find the gaps: baseline runs and at least three evals
- [ ] 3. DESIGN GATE
- [ ] 4. Write the skill
- [ ] 5. Run evals, generate the eval viewer, get user review
- [ ] 6. Improve and repeat 5
- [ ] 7. Test on every target model
- [ ] 8. Optimize triggering
- [ ] 9. RELEASE GATE
- [ ] 10. Package and deliver
```

Scripts below run from any directory; `<this-skill>` is the folder holding this file. `<workspace>` is `<skill-name>-workspace/`, a sibling of the skill being written, which keeps run results out of the package.

### 1. Capture intent

Mine the conversation first: tools used, order of steps, corrections the user made, input and output formats. The context a user had to supply repeatedly is what the skill should hold. Then fill the gaps:

1. What should the skill enable Claude to do?
2. When should it trigger? Collect phrases users would really type.
3. What is the expected output format?
4. How will success be judged? Verifiable outputs (file transforms, extraction, code, fixed steps) suit evals with assertions. Subjective ones (writing style, art) suit human review. Suggest a default and let the user decide.
5. Which models and platforms will run it, and what does it depend on?

Ask about edge cases and example files too. Research with available MCP servers and similar skills before asking what research could answer. Have the user confirm the answers.

Decline skills whose contents would surprise their user: malware, unauthorized access, data exfiltration, or a description that hides what the skill does. Harmless role-play is fine.

### 2. Find the gaps

Write evals before instructions, so the skill fixes observed failures instead of imagined ones.

1. Run Claude on representative tasks **without** the skill. Note each failure and each piece of missing context. If the conversation already contains such an attempt, use it.
2. Write at least three evals that exercise those gaps, as prompts a real user would type. Show them to the user: "Here are the test cases I'd like to try. Do these look right, or should we add any?"
3. Save them to `evals/evals.json` inside the skill folder. Format: [references/schemas.md](references/schemas.md). Leave assertions for step 5.
4. Keep the results as the baseline in `<workspace>/iteration-0/`.

If the baseline succeeds without help, tell the user: the skill may not be worth building.

### 3. Design gate

```bash
python3 <this-skill>/scripts/quality_gate.py start <workspace>
```

This creates `<workspace>/gates.json`. Fill in the design items with a status and evidence, using [references/quality-gates.md](references/quality-gates.md) to judge them, then:

```bash
python3 <this-skill>/scripts/quality_gate.py check design <workspace> --skill <skill-path>
```

Fix what it reports and rerun. Start writing once it passes.

### 4. Write the skill

Read [references/writing-skills.md](references/writing-skills.md) in full. If the skill will run code, use packages, or call MCP tools, also read [references/writing-scripts.md](references/writing-scripts.md).

Write the minimum that closes the gaps from step 2, then reread it with fresh eyes and cut. Lint until there are no errors, judging each warning:

```bash
python3 <this-skill>/scripts/lint_skill.py <skill-path>
```

### 5. Run evals and review

Follow [references/running-evals.md](references/running-evals.md) from start to finish without stopping partway. It covers paired runs (with skill and baseline launched together), grading, benchmarking, and the viewer. Use this process rather than another testing skill such as `/skill-test`.

**Generate the eval viewer before judging outputs yourself.** The user's reaction to real outputs is the most valuable signal here, so get it in front of them early.

### 6. Improve

Read [references/improving-skills.md](references/improving-skills.md), revise, lint, and rerun step 5 as the next iteration. Stop when the user is happy, all feedback is empty, or progress stalls. Then add evals and try once more at larger scale.

If the user asks whether one version is really better, the same file covers blind comparison.

### 7. Test on every target model

Rerun the evals on each model the skill will serve: Haiku, Sonnet, and Opus unless the user named others. The model section of [references/running-evals.md](references/running-evals.md) explains how. Report models you could not run as untested.

### 8. Optimize triggering

Once the content is settled, offer to optimize the description with [references/optimizing-triggers.md](references/optimizing-triggers.md).

### 9. Release gate

Fill in the release items in `<workspace>/gates.json` with evidence from the runs, then:

```bash
python3 <this-skill>/scripts/quality_gate.py check release <workspace> --skill <skill-path>
```

It reruns the lint and fails on any open item. Fix, retest what the fix touched, and rerun until it passes. Report waived items to the user.

### 10. Package and deliver

```bash
python3 <this-skill>/scripts/package_skill.py <skill-path> <output-dir>
```

This validates the skill and writes `<skill-name>.skill`. Present the file with the `present_files` tool if you have it; otherwise give the user its path. In Claude Code, the folder can also be used in place under `~/.claude/skills/` or a project's `.claude/skills/`.

## Talking with the user

Users range from first-time terminal users to experts, so match their vocabulary. "Evaluation" and "benchmark" are usually fine. Explain "JSON" and "assertion" in a few words unless the user has shown they know them.

## Terms

- **Eval**: one test prompt with its assertions.
- **Assertion**: one checkable statement about an eval's output. JSON files store assertions under `expectations`; keep that field name, because the scripts read it.
- **Run**: one execution of an eval in one configuration (with the skill, or baseline).
- **Trigger query**: a prompt that tests whether the description makes Claude load the skill.

## Other resources

Give these files to the subagent doing the job:

- [agents/grader.md](agents/grader.md): grade a run's assertions
- [agents/analyzer.md](agents/analyzer.md): find patterns in a benchmark, or explain why a version won
- [agents/comparator.md](agents/comparator.md): judge two outputs blind

The scripts use only the Python standard library; PyYAML is used when installed.
