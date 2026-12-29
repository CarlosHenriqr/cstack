---
name: no-prose
description: Audit agent-facing markdown — skills, AGENTS.md, CLAUDE.md, rules files — claim by claim, encode enforceable rules in code and checks, delete dead prose, and shrink what always loads. Invocation-only. Use when the user says "no-prose", "audita minhas skills", "limpa o AGENTS.md", "audita o CLAUDE.md", "prosa demais nas skills".
---

# No prose

Agent-facing prose is a cost every session pays and a rule nobody can
enforce. Audit it claim by claim: what code can enforce leaves the
prose; what nothing enforces and nothing needs gets deleted; what
survives earns its bytes. Adapted from pstack's no-prose, with
credit, in cstack's words — scaled: enforce-first always, ablation
only when it justifies its cost.

## Principles

- **Enforce first.** A rule a type, lint, test, hook, or invariant
  can check belongs there, with proof the check fails when the rule
  breaks. Once encoded, the prose copy is deleted — two sources of
  truth drift.
- **Guardrails without code stay.** An operational or safety rule
  nothing can enforce is not dead prose. Deleting it because it is
  prose loses the rule, not the cost.
- **Always-on pays rent.** Files loaded every session — mode skills,
  AGENTS.md, CLAUDE.md — shrink hardest. On-demand references can
  afford depth; the entry point cannot.
- **Ablation is earned, not ceremony.** Blinded ablation of surviving
  prose runs only when the survivor is large enough that the eval
  cost is smaller than the bytes it might save, under the eval
  playbook with a pruning rule written before running.
- **Invocation-only.** This audit runs when the user asks, never as
  a reflex inside another task.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. **Inventory** — list the agent-facing files in scope with sizes,
   and mark which load always, which load on invocation, and which
   are references. Report bytes before touching anything.
2. **Classify each claim** — enforceable by code, operational
   guardrail, duplicated elsewhere, stale, or dead. One line per
   claim; no claim survives unclassified.
3. **Encode what can be encoded** — write the type, lint, test, hook,
   or invariant, prove it fails on a violation, then delete the prose
   it replaces.
4. **Delete the dead** — duplicates, stale facts, ceremony, and prose
   restating what the code already says. Guardrails without an
   enforcer stay, shortened to the rule itself.
5. **Shrink the always-on** — what remains in always-loaded files is
   routing, triggers, and rules that fire in any task. Depth moves
   to references read on demand.
6. **Ablate only if it pays** — when surviving prose is large enough
   to justify it, run blinded ablation under the eval playbook:
   pruning rule pre-registered, candidates sanitized, deterministic
   checks first. A small survivor skips this step with the reason
   stated; no invented ceremony.
7. **Report** — bytes before and after per file, rules encoded with
   their checks, prose deleted, guardrails kept and why. No safety
   rule lost is part of the report, not an assumption.

Answer in the user's language.
