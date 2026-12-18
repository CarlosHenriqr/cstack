# Subtract before you add

**When it applies:** Starting a feature or refactor on a heavy base (absorbed from pstack, with credit).

**Rule:** Remove dead weight first, then build on the simpler base. Deletion is reviewed work, not a side effect.

**In practice:** Dead feature flag and its branches deleted in their own commit before the new flow lands.
