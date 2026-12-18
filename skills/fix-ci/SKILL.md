---
name: fix-ci
description: Fix failing PR checks. Find the failing check, read its logs, reproduce locally when possible, apply the smallest focused fix, and prove the check would pass. Use when CI is red, a check failed, or the user says "CI quebrou", "check falhou", "corrige o CI", "pipeline vermelho".
---

# Fix CI

Red CI is a symptom. Fix the cause, not the check.

## Principles

- **Logs before guesses.** Read the failing step's actual output before
  forming a theory. The first real error, not the last line.
- **Reproduce locally.** Run the same command the check runs. If it
  passes locally, the difference (env, version, order, flakiness) is the bug.
- **Smallest focused fix.** One cause, one change. No drive-by refactors
  while CI is red.
- **Never silence the check.** Skipping tests, loosening lint, or pinning
  around a failure needs the user's explicit call, stated as a trade-off.
- **Flaky is a diagnosis, not an excuse.** Prove flakiness (rerun, timing,
  shared state) before claiming it.

## Workflow

1. List the PR's checks; identify which failed and since when (this PR or
   already red on the base branch?).
2. Read the failing logs; extract the first real error.
3. Reproduce locally with the same command and versions.
4. Fix the root cause; keep the diff minimal.
5. Rerun the exact failing command locally; show it green.
6. Push and watch the check; report the result, not the hope.

## Output

Which check failed and why, the fix in one or two lines, local proof, and
the new check status. If blocked (secrets, infra, permissions), say exactly
what is missing. Answer in the user's language.

## Steps

Copy these into the todolist before starting. A step you skip stays in
the list with `skip: <reason>`.

1. List checks; identify the failing one and whether base is already red.
2. Read the failing step's logs; extract the first real error.
3. Reproduce locally with the same command and versions.
4. Fix the root cause with the smallest focused change.
5. Rerun the exact failing command locally; show it green.
6. Push, watch the check, report the observed result.
