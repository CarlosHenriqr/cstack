---
name: investigate-bug
description: Investigate a bug to its root cause before fixing it. Use when something is breaking, erroring, or behaving unexpectedly. Also triggers on "investigar bug", "causa raiz", "por que está quebrando".
---

# Investigate bug

Do not fix anything before you know the cause. A guess with code on top
becomes two bugs.

1. **Reproduce.** Run the failing path and capture the exact error: message,
   stack trace, triggering input. If it does not reproduce, say so and ask
   for the missing step — do not invent one.
2. **Isolate.** Shrink to the smallest case that still breaks. Read that
   code path end to end before forming an opinion.
3. **One hypothesis.** Write one sentence: "it breaks because X". Test it
   with a log, a test, or a targeted read. If it falls, go back to step 2.
4. **Fix the cause, not the symptom.** The smallest change that removes the
   cause, without refactoring the surroundings.
5. **Prove it.** Run the reproduction again (must pass) and the neighboring
   tests (must not break). Show both outputs.

Deliver: root cause in one sentence, the diff, and the evidence it is fixed.
Answer in the language the user asked in.
