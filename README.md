# my-skills

Personal coding-agent skills by Carlos Henrique Ramos — how I work, packaged
as reusable instructions.

Inspired by Lauren Tan's (@poteto) pstack and Yudi Ganeko's ganeko-skills,
but written from my own routine: junior developer working with PHP and
JavaScript/TypeScript, studying AI agents, skills, and plugins.

Skills are written in English; each one answers in the language you ask in.

## Principles

- **Short skill, one job.** If a skill needs a manual, it is too big.
- **Prove it, don't claim it.** A good agent shows evidence: a passing test,
  a log, a reproduction, a reviewed diff.
- **Errors become rules.** When the agent fails the same way twice, the fix
  goes into the skill or an automated check — not into "remember this".
- **Less code, higher quality.** The smallest change that solves it, without
  refactoring what nobody asked for.

## Skills

| Skill | What it does |
| --- | --- |
| [`investigate-bug`](skills/investigate-bug/SKILL.md) | Investigates a bug to its root cause before proposing a fix |
| [`review-code`](skills/review-code/SKILL.md) | Reviews a diff for bugs, security risk, and simplification |
| [`study-concept`](skills/study-concept/SKILL.md) | Turns a technical concept into a short lesson with check questions |
| [`plan-feature`](skills/plan-feature/SKILL.md) | Plans a feature in small, verifiable steps |
| [`document-delivery`](skills/document-delivery/SKILL.md) | Documents a delivery: short PR description and full Jira card documentation, from evidence |

## Install

Each skill is a folder with a `SKILL.md` (frontmatter `name` + `description`,
then instructions). For Claude Code, copy or symlink a skill folder into
`~/.claude/skills/`:

```bash
git clone https://github.com/CarlosHenriqr/my-skills.git
cp -r my-skills/skills/investigate-bug ~/.claude/skills/
```

Install one or all — each works on its own.

## How this repo evolves

A new skill only lands after I have run the workflow by hand a few times.
When a skill fails, I fix the skill, not just the result.
