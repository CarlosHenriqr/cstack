---
name: refactoring
description: Restructure code without changing behavior, in verifiable steps, tests green throughout. Use when the user says "refatora", "reestrutura", "limpa essa arquitetura", or code is hard to change safely.
---

# Refactoring

Behavior stays. Structure improves. Proof at every step.

## Principles

- **Tests are the contract.** Green before, green after each step. No
  test home means characterization tests first, or a smaller scope.
- **Subtract before you add.** Dead code and legacy paths leave before
  new structure arrives.
- **Migrate callers, then delete.** No permanent compatibility shims for
  internal APIs; one wave, then the old shape is gone.
- **Separate from feature work.** A refactor PR tells one story. Mixing
  behavior change in hides both.
- **Stop at good enough.** The goal is cheaper future change, not purity.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. State what future change this refactor makes cheaper, and why now.
2. Baseline: run the relevant tests; record green.
3. Delete dead weight first; re-verify.
4. Restructure in small steps; tests green after each.
5. Migrate callers; delete the legacy shape in the same wave.
6. Show diff stats and test results before/after.

Answer in the user's language.
