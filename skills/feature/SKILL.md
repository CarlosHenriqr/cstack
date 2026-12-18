---
name: feature
description: Build a feature end to end — understand, design if needed, slice into verifiable units, implement, verify, ship. Use for new functionality, or the user says "implementa essa feature", "nova funcionalidade", "cria essa tela/endpoint".
---

# Feature

Smallest version that delivers the outcome, verified at every slice.

## Principles

- **Outcome first.** One sentence: who gets what capability. Scope cuts
  are decisions; state them.
- **Understand before building.** Unfamiliar area goes through `why`;
  contested shape goes through `architect` or `arena`.
- **Verifiable slices.** Each slice ends in a check someone can run.
  No big-bang integration at the end.
- **Fit the codebase.** Existing patterns, names, and boundaries win over
  personal preference.
- **Done means proven.** Feature exercised the way a user would, tests
  green, diff reviewed by its own author first.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. Restate outcome, constraints, and explicit out-of-scope.
2. `why`/`architect` when the area or shape is unclear.
3. Slice into ordered units, each with its verification.
4. Implement slice by slice; verify each before the next.
5. `unslop` pass, then self-review the full diff.
6. Prepare the PR with `make-pr-easy-to-review` + `document-delivery`.
7. `babysit` until mergeable when asked.

Answer in the user's language.
