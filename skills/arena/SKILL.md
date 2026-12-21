---
name: arena
description: Run N parallel candidates at the same task, pick the strongest base, and graft the best parts of the others into it. Use for contested designs, tricky implementations, or when the user says "arena", "joga na arena", "várias abordagens", "bakeoff".
---

# Arena

One attempt is a guess. Several independent attempts, judged, are evidence.

## Principles

- **Independent candidates.** Each candidate gets the same brief and does
  not see the others' work. Shared context kills the diversity you paid for.
- **Diversity on purpose.** Vary model, approach angle, or constraints per
  candidate (see `cstack-models.md` for the arena panel). Identical
  candidates waste the run. When every seat runs the same model —
  the portable all-`inherit` config does this — angle diversity is
  mandatory, not optional: each seat gets a named angle or
  constraint (simplicity, performance, risk, smallest diff), and
  the report declares the panel correlated: same model, different
  briefs. (Real-use catch: panels of three GPT models became three
  copies of the session model when the config went portable.)
- **Judge on criteria set before the run.** Correctness, simplicity, diff
  size, fit with the codebase. Deciding criteria after seeing results is
  rationalization.
- **Graft, don't average.** Pick one base; transplant the strongest parts
  of the losers. A merged compromise of everything is worse than each.
- **No spawn, no arena.** A strategic arena is still an arena: the
  candidates are proposals, and spawning them stays mandatory.
  Skipping spawn or graft downgrades the result to architect — call
  it that, never an arena result. (Real-use catch: a 1.0 design
  claimed an arena outcome while marking spawn and graft as skipped.)
- **Cost is real.** Arena burns multiples of a normal run. Use it when the
  decision is contested or expensive to reverse, not for routine work.

## Workflow

1. Write the brief once: goal, constraints, done criteria, judging criteria.
2. Spawn candidates in parallel, isolated (own branch/worktree when code).
3. Run each candidate's proof: tests, reproduction, diff stats.
4. Judge against the criteria; name the base and why.
5. Graft the best parts of the others; re-verify the combined result.
6. Report: winner, what was grafted, what was rejected and why, total cost.

## Output

The chosen result with proof it works, the panel that ran, a short
scorecard of candidates, the grafts applied, and total cost. Without
panel, scorecard, and cost in the report, do not claim an arena ran. Answer in the user's language.

## Steps

Copy these into the todolist before starting. A step you skip stays in
the list with `skip: <reason>`.

1. Write the brief once: goal, constraints, done and judging criteria.
2. Pick the panel from `cstack-models.md`; vary model per seat, or
   — same model on every seat — assign each seat a named angle.
3. Spawn candidates in parallel, isolated; same brief, no cross-talk.
4. Collect each candidate's proof: tests, reproduction, diff stats.
5. Judge against the criteria set in step 1; pick the base, say why.
6. Graft the strongest parts of the others; re-verify the combination.
7. Report winner, grafts, rejections with reasons, and total cost.
