---
name: interrogate
description: Adversarial review of a design, diff, or plan — hunt blind spots, challenge premises, multi-model when available. Use when the user says "interroga", "review adversarial", "acha os furos", "stress test", "desafia isso".
---

# Interrogate

Agreement is cheap. A found blind spot before shipping is not.

## Principles

- **Attack the premise first.** The load-bearing assumption, stated
  plainly, then tested. Most failures are premise failures.
- **Findings need teeth.** Each finding: what breaks, under what
  condition, how bad, and the evidence or the test that would prove it.
- **Independent eyes.** A reviewer who wrote the change reviews their
  intent, not the code. Fresh subagent or another model when available
  (judgment role in `cstack-models.md`).
- **Same model, different lens.** When the reviewers panel runs one
  model on every seat (portable all-`inherit` config), give each
  reviewer a distinct lens — premise, correctness, blast radius —
  and say in the report that the panel is correlated: shared blind
  spots survive three copies of one model.
- **Severity decides the artifact.** Correctness gaps block; cosmetics
  get noted. No finding inflation to look thorough.
- **Steelman before striking.** State the strongest version of the
  design, then attack that.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. Restate the design/diff and its load-bearing premises.
2. Spawn the reviewers panel from `cstack-models.md` when the stakes
   warrant it; same model on every seat means one named lens each.
3. For each premise: what would make it false? Check or test it.
4. Walk failure modes: edges, concurrency, partial failure, abuse,
   rollback, observability gaps.
5. Rank findings by severity with evidence.
6. Recommend: fix now, accept with detection, or redesign — per finding.

Answer in the user's language.
