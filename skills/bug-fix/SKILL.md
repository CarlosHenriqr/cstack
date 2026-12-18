---
name: bug-fix
description: Fix a bug from reproduction to verified fix. Reproduce first, find the root cause, smallest change, regression test. Use when something is broken, or the user says "corrige esse bug", "tá quebrado", "erro em produção".
---

# Bug Fix

No reproduction, no fix. A change without a failing case is a guess.

## Principles

- **Reproduce before touching.** Failing test, script, or exact steps.
  If you cannot reproduce, that is the first finding; report it.
- **Root cause, not symptom.** Trace to the first place the system went
  wrong. A guard is a fix only when the state it handles is legitimate.
- **Smallest change that fixes it.** No drive-by refactors in a bug fix.
- **Regression test earns its place.** The reproduction becomes a test
  that fails before and passes after, when the codebase has a test home.
- **Check siblings.** Same bug pattern elsewhere? Search and say so.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. Restate the bug: expected vs observed, scope, since when.
2. Reproduce it; capture the failing evidence.
3. Trace to root cause with citations (file, line, commit if relevant).
4. Apply the smallest fix at the cause.
5. Prove: reproduction now passes, related tests green, diff shown.
6. Search for the same pattern elsewhere; report or fix per scope.
7. Close with `document-delivery` when a PR or card needs the write-up.

Answer in the user's language.
