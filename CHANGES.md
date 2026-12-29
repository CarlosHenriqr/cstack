# CHANGES

Release changelog, one `## <version> - <title>` entry per release,
newest first. Every version bump adds its entry here in the same commit:
what changed, in behavior terms, and why. Entries describe what a user
of the plugin would notice, not the commit list.

## 0.16.3 - No prose, scaled

Fourth version from the upstream audit. `no-prose`, adapted from
pstack with credit and scaled to this catalog: audit agent-facing
markdown claim by claim, encode enforceable rules in types, lints,
tests, hooks, or invariants with proof the check fails, delete dead
and duplicated prose, and shrink always-loaded files hardest.
Operational guardrails nothing can enforce stay, shortened to the
rule. Blinded ablation of surviving prose runs only when the
survivor is large enough to justify the eval cost, under the v0.16.0
eval playbook with a pre-registered pruning rule — no ceremony for
small files. Invocation-only. Catalog 26 to 27 skills.

## 0.16.2 - Worker rules and delegation principles

Third version from the upstream audit. Delegation now carries the
operator's rules explicitly: `skills/cstack-mode/worker.md`, adapted
from pstack with credit, states the bar for started agents — the
kickoff's bar is the whole bar, never ask a person a question on
reversible work, evidence not activity, PRs open ready, premise
breaks get reported, context window guarded. The first line of every
kickoff points to it by absolute path; a kickoff without the pointer
is a defect. Both plugin agents read it before working. Four
principle leaves join the index, absorbed with credit:
`attack-the-premise`, `build-the-lever`, `guard-the-context-window`,
and `never-block-on-the-human`. Catalog stays at 26 skills.

## 0.16.1 - Reflect

Second version from the upstream audit. `reflect` was deferred until
real sessions existed to feed it; they do now — v0.15.7 through
v0.16.0 all came from real use. The new skill, adapted from pstack
with credit, mines the current session for corrections and repeated
failures, keeps only findings that will still hold in six months and
would change future behavior, routes each to the skill the session
used or to a check that can enforce it, and presents Accepted,
Rejected, and Backlog lists. It never edits a plugin cache and never
publishes on its own; approval comes first. Catalog 25 to 26 skills.
`automate-me` stays out: cstack-mode is already the mode.

## 0.16.0 - Eval with controls

First version from auditing upstream pstack v0.15.51 against cstack.
Comparing models, skills, prompts, or configs now routes to an eval
playbook adapted from pstack with credit: decision rule and threshold
written before running, paired control, negative control when the
harness could reward noise, ablation for multi-part changes,
deterministic checks before any judge, blinded judging with sanitized
names and swapped pairwise order, repeats reported with spread, and a
contamination audit. The `explain-the-number` principle joins the
leaves: baseline, denominator, spread, and limiter on every reported
number. No new skills; the catalog stays at 25.

## 0.15.9 - Configured effort is not effective effort

Seventh real-use catch, from the weekly model watch: a host default
model migration can reset saved effort while the aliases in
`cstack-models.md` still look right, so `@high` roles can silently
run at the host default. Setup now separates configured model/effort
from effective runtime effort, flags mismatches, marks unknown
effort as unverified instead of assuming it matches, and offers
reapplying the current map before accept-as-is. The README tells
users to re-run setup after a host default-model change. No new
skills; the catalog stays at 25.

## 0.15.8 - The full map is an option, not a workaround

Sixth real-use catch: configuring Claude Code models, the setup
prompt offered only presets — accept all-`inherit`, pin heavy
roles, pin mechanical roles — while the maintainer had a complete
per-role map in mind, so it went in through "type something
else". Presets are now named a starting point, not the ceiling:
setup always offers configuring every role as an explicit option
beside accept-as-is and presets, walks or accepts the complete
map, validates it against the detected set, and writes model
aliases exactly as detected instead of full model IDs.

## 0.15.7 - One config, both hosts

Fifth real-use catch: the maintainer's `~/cstack-models.md` pinned
GPT slugs from Codex; using cstack in Claude Code meant rewriting
every role to `inherit` by hand, because setup only knew how to
tune one host. Setup now asks the scope first — one host, or
portable across Codex and Claude Code (`inherit` everywhere, effort
levels kept, slug validation skipped, Codex TOML agents without a
`model` line) — and recognizes an all-`inherit` file as portable
instead of unavailable. Portable panels run one model on every
seat, so arena now mandates a named angle per seat and interrogate
a named lens per reviewer, with the panel declared correlated in
the report.

## 0.15.6 - The 1.0 contract

The 1.0 criterion is accepted and written down in
docs/release-1.0.md: a reliability promise over install, configure,
route, delegate, and upgrade on Codex and Claude Code, catalog frozen
during the RC, single-skill dependency behavior defined, a public
gate before the independent pilot, and a verification matrix whose
rows close only with observed evidence. No behavior change.

## 0.15.5 - No spawn, no arena

Fourth real-use catch, closing the first-use roteiro: designing the
1.0 launch, the session claimed an arena result while marking spawn
and graft as skipped, with no panel, scorecard, or cost. A strategic
arena is still an arena — candidates are proposals, spawning stays
mandatory. Skipping spawn or graft downgrades the result to
architect, and without panel, scorecard, and cost in the report, an
arena may not be claimed.

## 0.15.4 - Routing you can see

Third real-use catch: after an upgrade reset hook approval while a
competing mode stayed approved, a session was routed by the other
mode with no visible sign — the user could not tell who routed it.
cstack-mode now opens the first reply with one line naming the route
(`cstack-mode → why`, simple tasks `cstack-mode → direct`), via the
SessionStart hook and the Classify step, with an eval. No line means
the hook did not route: that absence is the diagnosis.

## 0.15.3 - One timezone, and re-trust the hook

Second real-use catch: investigating scheduled-job delays, the
answer mixed UTC dates with local times, producing wrong dates, a
future timestamp and delays computed across timezones. `why` gains
the one-timezone principle plus an eval. README Upgrade now says to
re-trust the SessionStart hook after upgrading on Codex — contents
changed, approval resets, sessions go unrouted until approved.

## 0.15.2 - Identifiers verbatim

First real-use catch: documenting v0.15.1, `document-delivery`
printed the commit hash truncated to 39 characters. New principle:
identifiers (hashes, card keys, branches, versions) are copied
exactly from the evidence and checked whole before delivering, with
an eval for it.

## 0.15.1 - Setup writes where you can find it

`setup-cstack` now names its write path: same place it loaded from,
`~/cstack-models.md` on a fresh setup, repo root as per-project
override — never the plugin's own repo. README Install gains First
run (trust the hook, run setup once) and Upgrade instructions for
both agents.

## 0.15.0 - Setup, refined

`setup-cstack` reaches the original's standard: per-playbook panel
roles (why investigators, how critics, arena/architect runners,
interrogate reviewers — list length sets subagent count), hard
validation against detected models, current-state table with
needs-a-choice marks, idempotent whole-file rewrite.
`cstack-models.example.md` carries the new shape.

## 0.14.0 - Merge conflicts and TypeScript rules

`fix-merge-conflicts` closes the PR cycle's obvious hole: resolve by
intent, never blind `--ours`/`--theirs`, prove with tests.
`typescript-best-practices` is the short enforced list (no silent
`any`, errors at the boundary, domain modeling), adapted to real
workflow — new rules enter from real problems. Twenty-five skills.
`reflect` and `automate-me` deliberately deferred until real-use
sessions give them material.

## 0.13.0 - SessionStart hook

`hooks/hooks.json` routes every session through `cstack-mode` at
startup — the plugin is on without being invoked, on both Claude Code
and Codex (same file, plugin-root env var per runtime). Codex asks to
review and trust the hook once via `/hooks`.

## 0.12.0 - Batch 3 and invariants

Batch 3, understanding: `how`, `teach`, `technical-writing` and
`what-did-i-get-done`, routed with evals — twenty-three skills.
`tools/check-invariants.py` validates frontmatter, mode routing,
README coverage, manifest versions and the CHANGES entry before a
release; it would have caught the v0.6.0 silent-edit bug.

## 0.11.0 - Principle leaves

The twelve principles split from one `principles.md` into leaves under
`skills/cstack-mode/references/principles/`, indexed in the mode with
when each applies. Read on demand, only the leaf that applies; when a
principle changes a choice, cite it and the choice it changed.

## 0.10.0 - Agents

`agents/` joins the plugin: `cstack-agent`, the default delegate that
reads `cstack-mode` before working so principles survive delegation,
and `cstack-reviewer`, read-only independent eyes for `interrogate`
and PR review. Claude Code loads them from the plugin; on Codex,
`setup-cstack` generates the TOML custom agents in `~/.codex/agents/`
from the markdown source. `cstack-mode` delegation now names them.

## 0.9.1 - Changelog

`CHANGES.md` added, backfilled from 0.1.0. Every release from now on
documents itself here in the same commit that bumps the version.

## 0.9.0 - Batch 2: quality and risk

`blast-radius`, `tdd`, `interrogate` and `figure-it-out` join the
library, each with numbered Steps and evals, routed from `cstack-mode`.
Nineteen skills total.

## 0.8.0 - Stepped playbooks

`why`, `architect`, `arena`, `babysit` and `fix-ci` gain numbered Steps;
`cstack-mode` gains playbook discipline (copy steps into the todolist,
skipped steps stay with `skip: <reason>`). New task-type playbooks:
`bug-fix`, `feature`, `refactoring`, `shipping`. Fifteen skills.

## 0.7.0 - Arena and per-role models

`arena` runs independent parallel candidates on one brief, judges them
against criteria set before the run, grafts the best parts of the
losers. `setup-cstack` writes `cstack-models.md` (model and effort per
role: feature, bug-fix, judgment, prose, mechanical, verification,
arena panel); `cstack-mode` reads it when delegating. Eleven skills.

## 0.6.1 - PR-cycle routing fix

The 0.6.0 publish silently missed the `cstack-mode` routing rows and
README entries for the four new skills, so the orchestrator would not
call them. Routes and table fixed and verified in the repo.

## 0.6.0 - Batch 1: PR cycle

`babysit`, `fix-ci`, `get-pr-comments` and `make-pr-easy-to-review`,
own versions with evals. Six principles absorbed from pstack with
credit; README gains an "Inspired by" section. Nine skills.

## 0.5.0 - Orchestrator triggers

`cstack-mode` gains in-task triggers: restate goal first, prototype
resolvable forks, unslop before commit, measured numbers state limits,
mid-task defects get artifacts by severity, irreversible writes pause,
"no" is an acceptable answer.

## 0.4.0 - Architect and unslop

Design-before-code and post-implementation cleanup playbooks, with
evals. Five skills: `cstack-mode`, `why`, `architect`, `unslop`,
`document-delivery`.

## 0.3.0 - Why

Read-only, evidence-cited investigation playbook: fact, inference and
unknown separated, next step named.

## 0.2.1 - Complexity triage

`cstack-mode` routing by task complexity and size: simple goes direct,
understand-first routes to `why`, design to `architect`, cleanup to
`unslop`, delivery to `document-delivery`.

## 0.2.0 - cstack skeleton

Plugin renamed from `my-skills` to `cstack`. `cstack-mode` entry skill
with named principles, routing and evals; `document-delivery` as the
first playbook. Repo still named `my-skills`.

## 0.1.0 - Plugin packaging

Repo packaged as an installable plugin for Codex
(`.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`) and
Claude Code (`.claude-plugin/`), marketplace `carloshenriqr`. Content
translated to English with Portuguese trigger phrases kept; only
Carlos's own `document-delivery` skill, refined from his
`jira-documentation`.
