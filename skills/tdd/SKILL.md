---
name: tdd
description: Test-driven development when it earns its keep — failing test first, smallest code to green, refactor. Use only when the user explicitly asks for TDD or a regression test, or the bug has an obvious cheap local test target. Triggers "TDD", "teste primeiro", "teste de regressão".
---

# TDD

A test that never failed proves nothing.

## Principles

- **Red first, seen red.** Write the test, run it, watch it fail for the
  right reason. A test that passes immediately tests nothing new.
- **Smallest green.** The least code that passes. Elegance comes in the
  refactor step, with the test as the net.
- **Behavior, not implementation.** Assert what users can observe, so
  internals can change without rewriting tests.
- **TDD where it pays.** Logic with edges, regressions, parsers, money.
  Glue code and throwaway scripts get verification, not ceremony.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. Name the behavior in one sentence; pick the cheapest test home.
2. Write the failing test; run it; confirm it fails for the right reason.
3. Write the smallest code that passes.
4. Refactor under green; rerun.
5. Add the edge cases the first test exposed; repeat red-green.
6. Show the red and green runs as evidence.

Answer in the user's language.
