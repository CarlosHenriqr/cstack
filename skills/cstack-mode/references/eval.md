# Eval

Compare models, skills, prompts, or configurations only as far as the
decision requires. An eval that cannot change the decision is theater;
a decision made from an uncontrolled comparison is rationalization.

Adapted from pstack's eval playbook, with credit, in cstack's words.

## Steps

1. **Name the decision** — what will be adopted, kept, or dropped for
   each outcome? Write the decision rule and threshold before running
   anything. If no result would change the choice, do not run the eval.
2. **Size it to the stakes** — a reversible preference needs a small
   paired comparison; a default model, a published skill, or a costly
   workflow earns more tasks, repeats, and controls. State the budget
   before spending it.
3. **Pilot first** — run one task end to end to catch broken setup,
   leaked answers, unusable scoring, and tasks that do not separate
   the candidates. Fix the harness before collecting evidence.
4. **Pair every comparison** — same task, same starting state, same
   prompt, same tools, same time or token budget unless that budget is
   the variable. Change one thing at a time; when a change has several
   parts, ablate them so the result names the part that mattered.
5. **Include controls** — keep the current setup as the paired control.
   Add a negative control when the harness could reward noise: a task
   where the expected answer is no change, no finding, or failure. A
   candidate that wins everywhere, including where it should not, is
   measuring the harness.
6. **Check deterministically before judging** — tests, invariants,
   exact identifiers, file diffs, and other mechanical checks run
   first. A judge model only scores what those checks cannot settle.
7. **Blind the judge** — sanitize candidate names, model names, and
   ordering clues. For pairwise judging, run both orders; a verdict
   that flips with position is a tie or a bias finding, not a win.
   Prefer a judge from another family or vendor when one is available.
8. **Repeat and report spread** — one run is an anecdote. Repeat
   enough for the stakes and report the range or disagreement, not
   only the average or the best run.
9. **Audit contamination** — candidates must not see each other's
   answers, the expected solution, the scoring rubric beyond what the
   real task provides, or a transcript that gives away the result.
   Fresh sessions by default; name any state that carried over.
10. **Decide by the written rule** — apply the threshold from step 1
    role by role or part by part, not as an all-or-nothing verdict.
    Report what was measured, what limits it, and what remains
    unmeasured. Changing the rule after seeing results starts a new
    eval, it does not finish this one.

## Report

One table per decision: candidate, task, deterministic checks, judge
result when used, cost or time, and outcome under the written rule.
Name the limiter on every number — task count, repeats, judge, budget,
or contamination risk — following `explain-the-number`.
