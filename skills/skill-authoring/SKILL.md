---
name: skill-authoring
description: Creates a new Agent Skill that follows the official authoring best practices.
disable-model-invocation: true
argument-hint: "[what the skill should do]"
---

# Skill authoring

Create the skill the user describes, with **the guide** as the authority on every authoring choice: [skill-authoring-best-practices.md](../../docs/skill-authoring-best-practices.md).

This skill may be installed through a symlink. Resolve the link from this file's real location (`realpath`).

## 1. Read the guide

Read it in full, in consecutive ranges if one read truncates it. Skip "Advanced: Skills with executable code" unless the new skill will run scripts, install packages, or call MCP tools.

If the guide can't be found, stop and tell the user.

Done when you have read through the final heading, "Checklist for effective Skills".

## 2. Find the gap

Mine the request and the conversation for what the skill must do, when it should fire, and what the user had to explain or correct. Ask only for what neither answers.

Then follow "Build evaluations first": write three scenarios and run each in a fresh subagent without the skill. A failure already seen in the conversation counts as a run.

Done when each scenario has a baseline result, and the failures name what the skill must add. If the baseline passes them all, tell the user the skill may not be worth building and let them decide.

## 3. Draft

Write the minimum that closes the gap. Put it where the user said; otherwise in `skills/<name>/` at the repository root, or `.claude/skills/<name>/` if the repository has no `skills/` folder.

Done when every sentence traces to a baseline failure or a requirement the user stated.

## 4. Verify

1. Rerun the scenarios in fresh subagents, giving each the path of the new `SKILL.md`. Fix the skill and rerun until each beats its baseline.
2. Mark every item in the guide's "Checklist for effective Skills" as pass, fail, or not applicable, with evidence. Fix each fail. Items you can't run here, such as other models or team feedback, stay **untested**.

Done when no item is a fail. Report the skill's path, baseline against final result per scenario, and the untested items.
