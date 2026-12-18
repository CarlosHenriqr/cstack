---
name: shipping
description: Land finished work — final checks, merge readiness, release notes, post-merge verification. Use when the user says "sobe pra produção", "faz o deploy", "mergeia e lança", "shipping".
---

# Shipping

Finished is not shipped. Shipping is verified in the real environment.

## Principles

- **Mergeable first.** Green checks, approvals, no conflicts — `babysit`
  owns that loop; shipping starts after.
- **Irreversible steps pause.** Deploys, migrations, data changes get an
  explicit go from the user, with rollback named before starting.
- **Verify after, in production terms.** The real endpoint, the real
  page, the real job — not "deploy succeeded" from the pipeline alone.
- **Rollback is part of the plan.** How to undo, how long it takes, what
  data it touches. Written before, not improvised during.
- **Close the loop.** Card updated, notes written, watchers told.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. Confirm mergeable state and the exact change set shipping.
2. Name risks, migrations, and the rollback path; get the user's go.
3. Merge/deploy in the agreed order.
4. Verify in the real environment; capture evidence.
5. Watch the first signals (errors, latency, jobs) for an agreed window.
6. Update card/docs via `document-delivery`; report shipped state.

Answer in the user's language.
