---
name: why
description: Understand before touching. Read-only investigation that answers why something exists and how it works today, with evidence. Use when a task is complex, unfamiliar, or risky enough that coding first would be guessing. Also triggers on "por que isso existe", "como funciona", "preciso entender", "investiga pra mim".
---

# Why

Understanding is a deliverable. This playbook changes nothing; it produces
an answer you can act on.

## Principles

- **Read-only.** No edits, no commits, no "quick fixes" along the way.
- **Evidence or it didn't happen.** Every claim cites a file, a line, a
  commit, or a log. No citation, no claim.
- **Separate fact, inference, unknown.** Say which is which. An honest
  "unknown, and here is how to find out" beats a confident guess.
- **Answer the question asked.** Depth serves the decision, not the
  other way around.
- **One timezone.** Timestamped evidence declares its timezone and is
  converted to a single one before any comparison or delay math.
  Sanity-check the result: a future timestamp or a delay computed
  across timezones means the conversion is wrong. (Real-use catch:
  UTC dates paired with local times produced wrong dates and delays.)

## Workflow

1. **Frame the question.** One sentence: what decision will this answer
   unlock? If the question is vague, sharpen it before investigating.
2. **Trace the code.** Entry point to exit: routes, services, jobs,
   config, data flow. Follow the actual path, not the folder names.
3. **Trace the history.** `git log` and blame on the key files: when did
   this appear, what problem was it solving, what changed since?
4. **Check the edges.** Who calls this, what breaks if it changes, which
   tests pin the current behavior?
5. **Stop when the decision is unblocked.** More detail after that is
   slop.

## Output

1. **Short answer** — 2–3 sentences, first.
2. **How it works today** — the traced path, with citations.
3. **Why it exists** — the original problem, from history and code.
4. **Risks and unknowns** — what is fragile, what could not be confirmed.
5. **Next step** — direct fix, architect first, or a question for a human.
   Name which, and why.

Answer in the language the user asked in.

## Steps

Copy these into the todolist before starting. A step you skip stays in
the list with `skip: <reason>`.

1. Frame the question and the decision it unlocks, in one sentence each.
2. Trace the code path entry to exit; cite file and line for each claim.
3. Trace history: git log/blame on the load-bearing lines; find the
   original problem the code solved.
4. Check edges: callers, what breaks if it changes, tests pinning behavior.
5. Separate fact, inference, unknown. Name what you could not verify.
6. Stop when the decision is unblocked; name the next step and its owner.
