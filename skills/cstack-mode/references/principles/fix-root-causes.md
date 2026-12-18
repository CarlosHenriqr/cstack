# Fix root causes

**When it applies:** A symptom fix is within reach (absorbed from pstack, with credit).

**Rule:** Trace to the first place the system went wrong. A guard is a fix only when the state it handles is legitimate.

**In practice:** Null check at the crash site hides the caller passing null; fix the caller, keep the guard only if null is a real state.
