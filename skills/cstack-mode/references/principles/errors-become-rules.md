# Errors become rules

**When it applies:** Same failure, correction, or review comment appears twice.

**Rule:** The second occurrence buys structure: a check, a test, a lint, a playbook line. "Remember this" is not a fix.

**In practice:** Two PRs missing the same env var in docs → document-delivery gains an explicit step, not a reminder.
