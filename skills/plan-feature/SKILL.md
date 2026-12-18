---
name: plan-feature
description: Plan a feature in small, ordered, verifiable steps before writing code. Use when the task is bigger than an obvious change. Also triggers on "planejar feature", "plano de implementação".
---

# Plan feature

A good plan fits on one screen, and every step proves it worked.

1. **Outcome in one sentence.** What becomes true when this is done, from
   the user's point of view.
2. **What already exists.** Read the neighboring code: the project's
   patterns, names, tests, and conventions outrank personal preference.
3. **Small steps.** Slice into pieces that compile and can be tested on
   their own, in dependency order. Each step gets a done criterion: a
   command that runs, a screen that opens, a test that passes.
4. **Named risks.** What can go wrong (migration, permission, legacy data,
   performance) and how each risk is detected early.
5. **Out of scope.** List what this feature deliberately does not do.

Show the plan and wait for approval before implementing. If the plan turns
out wrong mid-way, stop and replan — do not force it.
Answer in the language the user asked in.
