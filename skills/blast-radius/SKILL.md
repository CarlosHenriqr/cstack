---
name: blast-radius
description: Find what a change could break somewhere else before it ships, beyond the diff, and prove the fact that makes it safe by running real code. Use before risky changes, or when the user says "o que isso pode quebrar", "impacto dessa mudança", "blast radius".
---

# Blast Radius

The diff is what you changed. The blast radius is what can break.

## Principles

- **Callers, contracts, data.** Trace who calls it, what shape they
  expect, and what stored data assumes the old behavior.
- **Prove the safe-making fact.** "Nobody passes null here" is a claim;
  a grep, a type, or a run that shows it is proof.
- **Edges over center.** Empty, huge, concurrent, legacy rows, other
  tenants, retries. Breakage lives at the edges.
- **Name the residual risk.** What remains unproven ships as a stated
  risk with a detection plan, not as silence.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. State the change and the behavior contract it alters.
2. Map callers and consumers, including jobs, APIs, and stored data.
3. For each consumer: does the new behavior hold? Prove it by running
   code or tests, not by reading alone.
4. Probe edges: empty/huge/concurrent/legacy inputs.
5. List residual risks with how each would be detected in production.
6. Recommend: ship, shrink the change, or add a guard/test first.

Answer in the user's language.
