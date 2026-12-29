# Guard the context window

**When it applies:** Delegating, reporting back, or loading context
(absorbed from pstack, with credit).

**Rule:** Context is a budget. Load what the task needs, return
summaries and pointers instead of dumps, and keep long logs and
transcripts where they live. A report that floods the parent's
window costs the next decision.

**In practice:** A delegate returns files changed, proof, and pending
risks in a screenful — not the full test log.
