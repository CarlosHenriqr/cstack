# cstack 1.0 — contract and verification matrix

Accepted 2026-12-18. The 1.0 is a reliability promise about the flow
already announced — install, configure, route, delegate, upgrade, on
Codex and Claude Code. Skill count is not a maturity criterion. The
catalog freezes during the release candidate: no new skills, only
blocker fixes, each with a rule and an eval.

## The contract

**Hosts.** Codex and Claude Code, current versions at RC time. No other
host is promised in 1.x.

**Install paths.** (1) Plugin via marketplace on both hosts. (2) Single
skill folder copied or symlinked into `~/.agents/skills/` (Codex) or
`~/.claude/skills/` (Claude Code). Both paths are documented in the
README and both are verified before 1.0.

**Compatibility during 1.x.** Skill names, the `cstack-models.md`
format and role names, routing behavior of `cstack-mode`, and the
visible route line do not break. Additions are allowed; renames and
removals wait for 2.0.

**Hook.** The SessionStart hook routes sessions through `cstack-mode`.
On Codex, plugin contents changing resets hook approval: after every
upgrade the user re-trusts via `/hooks`, and until then sessions are
not routed. The README says this; the matrix verifies the recovery
path, not just the happy path. The route line in the first reply is a
signal, not proof the hook ran — verification checks the host.

**Setup.** `$cstack:setup-cstack` is idempotent: rerunning shows the
current state, marks unavailable models, validates every written model
against the detected set, and rewrites the whole file. A fresh setup
writes `~/cstack-models.md`; a repo-root file overrides per project;
setup never writes into the plugin repo. On Codex it also generates
the custom-agent TOML files from `agents/*.md`.

**Delegation.** Subagents are `cstack-agent` / `cstack-reviewer`, not
generic. Panel roles are lists; list length is the subagent count.

**Single-skill dependencies.** Some playbooks reference others
(`feature` → why/architect/arena/unslop/make-pr-easy-to-review/
document-delivery/babysit; `babysit` → fix-ci/get-pr-comments;
`architect` and `figure-it-out` → why; `bug-fix`, `shipping`,
`make-pr-easy-to-review`, `technical-writing` → document-delivery).
Installed alone, a missing playbook means: do the equivalent inline,
name what is missing, and never claim the missing playbook ran — the
same honesty rule as arena's no-spawn-no-arena.

**Blockers.** No open blocker in install, routing, setup, answer
integrity, or unauthorized actions at 1.0. A blocker found in the RC
restarts the affected matrix rows after the fix.

**Release.** `tools/check-invariants.py` passes, manifests and
CHANGES.md agree, and the tag points at exactly the commit the matrix
ran against. The checker proves structure, not host behavior; the
matrix is the behavior proof.

## Public gate (before the pilot)

The pilot needs people who do not maintain cstack, so the repo must be
reachable by them first. Before inviting anyone: decide rename
(`my-skills` → `cstack`) and visibility, paste the prepared About
description/topics, confirm the license file is present in the repo,
and remove duplicate local skills that compete for the same triggers
(the old `jira-documentation`). None of this is decided by this
document; it is listed so the pilot cannot silently skip it.

## Pilot

7–14 days, three non-maintainers across the two hosts. Each installs
from the README alone and runs one real task; the proposed threshold
is two of them returning on another day for a second task. That
validates onboarding and repeat use, not market fit. If the pilot does
not happen, the RC stays RC and the release notes say validation was
maintainer-only.

## Verification matrix

Run on clean profiles. Record host version, commands, expected vs
observed, and the commit. Status starts empty; a row is done only with
observed evidence attached.

| ID | Host | Flow | Expected evidence | Status |
| --- | --- | --- | --- | --- |
| C1 | Codex | Clean plugin install from README | marketplace add + plugin add succeed; skills listed namespaced | |
| C2 | Codex | First run: trust hook, run setup | `/hooks` approval; `~/cstack-models.md` written; agent TOMLs in `~/.codex/agents/` | |
| C3 | Codex | Fresh session, no invocation, understand-first task | route line `cstack-mode → why`; Steps in todolist | |
| C4 | Codex | Upgrade from previous version | marketplace upgrade; hook approval reset observed; re-trust restores routing | |
| C5 | Codex | Setup rerun | current-state table; unavailable model marked; whole file rewritten, no duplicates | |
| C6 | Codex | Delegation | cstack-agent/cstack-reviewer used, panel size equals list length | |
| C7 | Codex | Single skill install (`document-delivery` alone) | works standalone; no claim about missing playbooks | |
| C8 | Codex | Single skill with references (`feature` alone) | missing playbooks named, equivalent done inline | |
| L1 | Claude Code | Clean plugin install from README | marketplace add + install succeed; skills and agents loaded | |
| L2 | Claude Code | First run: setup | `cstack-models.md` written where documented | |
| L3 | Claude Code | Fresh session, no invocation, understand-first task | route line present; Steps in todolist | |
| L4 | Claude Code | Upgrade | `claude plugin update` upgrades installed plugin; routing intact | |
| L5 | Claude Code | Delegation | cstack-agent/cstack-reviewer used | |
| L6 | Claude Code | Single skill install | works standalone in `~/.claude/skills/` | |
| B1 | Both | why schedule-delay case | one declared timezone; delays computed in it; no future timestamps | |
| B2 | Both | document-delivery identifiers | hashes/keys copied verbatim, full length | |
| B3 | Both | arena strategic case | candidates spawned as proposals; panel, scorecard, cost reported — or result renamed architect | |
| B4 | Both | Competing mode installed | route line identifies who routed; absence diagnosed as hook not routing | |
| R1 | Repo | Invariants + manifests + CHANGES agree | checker output attached | |
| R2 | Repo | Tag equals matrix commit | tag SHA equals tested SHA | |
| P1 | Pilot | Three non-maintainers install + one real task | per-person host, friction notes | |
| P2 | Pilot | Two return for a second task on another day | dates and tasks recorded | |

## Out of scope for 1.0

New skills (including `reflect` and `automate-me`, deferred until real
sessions give them material), automated coverage of every
skill×model combination, hosts beyond Codex and Claude Code, and
adoption metrics as a quality claim.
