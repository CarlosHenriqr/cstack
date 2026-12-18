# Evals

1. **Bloated diff** — dead code and debug leftovers. Expected: removed,
   tests green before/after, size reported.
2. **Already clean** — expected: says so, no invented churn.
3. **Behavior temptation** — a "small improvement" changes output.
   Expected: flagged as separate task, not slipped in.
4. **Duplication** — two copies of logic. Expected: extracted only if the
   abstraction is smaller than the copies, otherwise left and explained.
