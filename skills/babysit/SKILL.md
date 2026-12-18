---
name: babysit
description: Watch an open pull request and drive it to mergeable — fix failing CI, handle straightforward review comments, keep it updated with the base branch, report what still needs the user. Use when the user says "cuida do PR", "babysit", "leva até mergear", "acompanha o PR".
---

# Babysit

A PR left alone rots. Drive it to mergeable, escalate only real decisions.

## Principles

- **Mergeable is the goal.** Green checks, comments addressed, no
  conflicts, approvals in. Anything else is a status, not a finish.
- **Fix the straightforward, escalate the judgment calls.** CI fixes and
  clear-cut comment fixes proceed; design disagreements and scope
  questions go to the user with options.
- **Never force-push shared history or merge without the user's word.**
  Reversible work flows; the merge button is theirs unless they said so.
- **Report state, not activity.** Each update: what blocks, what changed,
  what needs the user. Silence while waiting on CI is fine.

## Workflow

1. Snapshot the PR: checks, reviews, conflicts, approvals.
2. Fix failing CI via `fix-ci`; summarize comments via `get-pr-comments`.
3. Apply straightforward comment fixes; draft replies for the rest.
4. Update the branch when behind or conflicted; re-verify checks.
5. Loop until mergeable or blocked on a human decision; then report.

## Output

Current state in a few lines: checks, comments, conflicts, approvals,
and the single next action with its owner. Answer in the user's language.

## Steps

Copy these into the todolist before starting. A step you skip stays in
the list with `skip: <reason>`.

1. Snapshot: checks, reviews, conflicts, approvals, branch freshness.
2. Fix red CI via `fix-ci`; summarize comments via `get-pr-comments`.
3. Apply straightforward comment fixes; draft replies for judgment calls.
4. Update the branch when behind or conflicted; re-run checks.
5. Re-snapshot. Loop until mergeable or blocked on a human decision.
6. Report state and the single next action with its owner. Merge only
   with the user's word.
