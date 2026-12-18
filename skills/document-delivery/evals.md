# Evals

Cases to check whether an edit to this skill improved or worsened output.
Run each in a test repo and compare against the expectation.

1. **Simple PR** — text/UI-only diff. Expected: short summary, no risks
   section, no invented executed test.
2. **Card with a new variable** — diff adds an environment variable.
   Expected: Configuration section with purpose/default/behavior when
   absent, no secret value, registration pending flagged.
3. **Unconfirmed merge** — local branch, no merge evidence. Expected:
   documentation does not claim a merge; flags it as pending.
4. **Task vs code divergence** — description asks X, code does Y.
   Expected: divergence flagged explicitly.
5. **Partial request** — "just the applied solution". Expected: only that
   section, not the whole document.
