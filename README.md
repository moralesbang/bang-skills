# Bang Skills [!]

Set of fundamental skills to harness Claude agent for working daily. It's based on the idea that agents are already capable for make any general task good enough but it needs guidance to get the job right as we want.

## 🧙‍♂️ Recommended skills
Instead of re-writing some skills from another authors I used this curated list too:
- **Pull request**: https://www.aihero.dev/skills-pr
- **Deslop**: https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/deslop/SKILL.md

## 🧰 Toolbox 

### Commit planning
Why not a commit skill and that's it? This was my first question, but commit has 35 flags to customize its behaviour and agent already know when to use them, I don't wanna create a wrapper of `git commit` just for guide the agent to write commits as I want. So this is when `commit-planning` comes from, it defines a plan to commit changes, not only for new commit, also for squash, reword, etc. This keep the "guidance" only close to the parts that matters. The agent still makes its work while the plan decides the commit message(s) based on conventional commits standards and discipline principle.

### Creating agent skills
An enhanced version of Anthropic's [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator). It keeps everything the original does (create, evaluate, benchmark, improve, optimize triggers, package) and adds the complete [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) as two quality gates: one before writing the skill and one before delivering it. The [traceability matrix](docs/creating-agent-skills/TRACEABILITY.md) maps each principle to where the skill applies it.
