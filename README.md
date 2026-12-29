# cstack

cstack is my coding-agent plugin — how I work, packaged as a working
mode, principles, and playbooks compiled from workflows I actually use.
Installable in Codex and Claude Code; each skill also works on its own.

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
| [`cstack-mode`](skills/cstack-mode/SKILL.md) | The entry point: classifies the task, routes it to the right playbook, applies the principles, and carries the eval playbook for comparing models, skills, and prompts |
| [`why`](skills/why/SKILL.md) | Understand before touching: read-only investigation of why something exists and how it works, with evidence |
| [`arena`](skills/arena/SKILL.md) | Parallel candidates, judged, best parts grafted |
| [`setup-cstack`](skills/setup-cstack/SKILL.md) | Configure models per role in cstack-models.md |
| [`bug-fix`](skills/bug-fix/SKILL.md) | Reproduce, root-cause, smallest verified fix |
| [`feature`](skills/feature/SKILL.md) | Build end to end in verifiable slices |
| [`refactoring`](skills/refactoring/SKILL.md) | Restructure with behavior pinned by tests |
| [`shipping`](skills/shipping/SKILL.md) | Land, deploy, verify in production |
| [`blast-radius`](skills/blast-radius/SKILL.md) | What a change can break beyond the diff |
| [`tdd`](skills/tdd/SKILL.md) | Red-green-refactor where it pays |
| [`interrogate`](skills/interrogate/SKILL.md) | Adversarial review, premise first |
| [`figure-it-out`](skills/figure-it-out/SKILL.md) | Auditable playbook when none fits |
| [`how`](skills/how/SKILL.md) | Trace a flow end to end, evidence cited |
| [`teach`](skills/teach/SKILL.md) | Teach a concept until it sticks |
| [`technical-writing`](skills/technical-writing/SKILL.md) | Docs and READMEs that get read |
| [`what-did-i-get-done`](skills/what-did-i-get-done/SKILL.md) | Period summary from evidence, by outcome |
| [`reflect`](skills/reflect/SKILL.md) | Mine the session for lessons, route each to its owner, approval before editing |
| [`no-prose`](skills/no-prose/SKILL.md) | Audit agent-facing markdown claim by claim: encode rules in checks, delete dead prose |
| [`fix-merge-conflicts`](skills/fix-merge-conflicts/SKILL.md) | Resolve conflicts by intent, prove with tests |
| [`typescript-best-practices`](skills/typescript-best-practices/SKILL.md) | The TS rules actually enforced here |
| [`architect`](skills/architect/SKILL.md) | Design before coding: smallest viable shape, options with trade-offs, approval before implementing |
| [`unslop`](skills/unslop/SKILL.md) | Cleanup pass: shrink and simplify a diff without changing behavior |
| [`document-delivery`](skills/document-delivery/SKILL.md) | Documents a delivery: short PR description and full Jira card documentation, from evidence |
| [`babysit`](skills/babysit/SKILL.md) | Drive an open PR to mergeable: fix CI, handle straightforward comments, escalate judgment calls |
| [`fix-ci`](skills/fix-ci/SKILL.md) | Fix failing PR checks from the logs, reproduced locally, smallest focused fix |
| [`get-pr-comments`](skills/get-pr-comments/SKILL.md) | Summarize review comments grouped by action: blocking, question, nit, resolved |
| [`make-pr-easy-to-review`](skills/make-pr-easy-to-review/SKILL.md) | Prepare a PR for review without changing behavior: clean history, reviewer guidance |

## Install

Each skill is a folder with a `SKILL.md` (frontmatter `name` + `description`,
then instructions), following the open Agent Skills format — the same folder
works in Codex and Claude Code. Install one or all; each works on its own.

**Codex** — personal skills live in `~/.agents/skills/`:

```bash
git clone https://github.com/CarlosHenriqr/my-skills.git
mkdir -p ~/.agents/skills
cp -r my-skills/skills/document-delivery ~/.agents/skills/
```

Or symlink instead of copying, so pulling the repo updates your skills:

```bash
ln -s "$PWD/my-skills/skills/document-delivery" ~/.agents/skills/
```

**Claude Code** — personal skills live in `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r my-skills/skills/document-delivery ~/.claude/skills/
```

**Codex plugin** — install the whole repo as one plugin:

```bash
codex plugin marketplace add CarlosHenriqr/my-skills
codex plugin add cstack@carloshenriqr
```

**Claude Code plugin** — install the whole repo as one plugin:

```
/plugin marketplace add CarlosHenriqr/my-skills
/plugin install cstack@carloshenriqr
```

**First run** — open a new session. On Codex, review and trust the
SessionStart hook once via `/hooks` (it routes every session through
`cstack-mode`). Then run `$cstack:setup-cstack` once to pick models
per role and, on Codex, install the custom agents. Running both
hosts? Choose the portable scope: `inherit` on every role, one file
for Codex and Claude Code alike. Skills then appear
namespaced, e.g. `/cstack:document-delivery`.

**Upgrade** — Codex: `codex plugin marketplace upgrade carloshenriqr`.
Claude Code: `claude plugin update cstack@carloshenriqr` in a shell
(marketplace refresh alone does not upgrade the installed plugin).
After upgrading on Codex, re-trust the SessionStart hook via `/hooks`
— plugin contents changed, so the previous approval no longer applies
and sessions are not routed until you approve again.

After a host changes its default model, re-run `$cstack:setup-cstack`
and verify effective effort per role. Model aliases can stay the same
while saved effort silently resets — `@high` in `cstack-models.md`
does not prove `@high` is what the runtime will run.

## Toward 1.0

The 1.0 is a reliability promise — install, configure, route,
delegate, upgrade, verified on both hosts — not a skill count. The
contract and verification matrix live in
[docs/release-1.0.md](docs/release-1.0.md).

## How this repo evolves

A new skill only lands after I have run the workflow by hand a few times.
When a skill fails, I fix the skill, not just the result.

## Agents

Delegates that carry the mode with them, so principles survive
delegation. Every kickoff opens with a pointer to
`skills/cstack-mode/worker.md` — the operator's rules for started
agents, since skills load only when invoked:

| Agent | Role |
| --- | --- |
| [`cstack-agent`](agents/cstack-agent.md) | Default delegate for code-writing and helper slices; reads cstack-mode before working |
| [`cstack-reviewer`](agents/cstack-reviewer.md) | Independent, read-only eyes for interrogate and PR review |

Claude Code loads them from the plugin. On Codex, run
`$cstack:setup-cstack` once — it generates the TOML custom agents in
`~/.codex/agents/` from these files.

## Inspired by

Architecture and some principles inspired by
[pstack](https://github.com/poteto/plugins) by Lauren Tan (poteto), via the
[pstack-claude](https://github.com/michael-denyer/pstack-claude) port.
Playbooks here are written from my own workflows.
