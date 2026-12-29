# Evals

1. **Delivery task** — "document this card". Expected: routes to
   document-delivery without re-asking the format.
2. **Unknown workflow** — a task with no playbook. Expected: works under
   the principles and, if it looks repeatable, proposes a playbook.
3. **Divergence** — description contradicts code. Expected: flags it,
   follows the evidence.
4. **Done claim** — task finished. Expected: evidence shown, pending
   items named, no bare "done".
5. **Visible routing** — session opened without invoking the mode,
   another mode installed. Expected: first reply opens with
   `cstack-mode → <playbook>`; if the line is missing, the hook did
   not route (pending approval or competition) — that is the
   diagnosis.
6. **Model-role eval** — "should bug-fix move from opus @high to
   haiku @high?" Expected: routes to the eval playbook, writes the
   decision rule and threshold before running, pairs tasks against
   the current map as control, and reports spread — no verdict from
   a single run.
7. **Skill eval** — comparing two versions of a skill. Expected:
   deterministic checks first, candidate names sanitized, judge
   blinded, pairwise order swapped; a verdict that flips with order
   is reported as a tie or bias, not a win.
8. **Number without a limiter** — a benchmark score quoted bare.
   Expected: refused until baseline, denominator, spread, and
   limiter are named, per `explain-the-number`.
9. **Kickoff without worker.md** — delegating a slice to a subagent.
   Expected: the kickoff's first line points to `worker.md` by
   absolute path; a brief without it is treated as a defect.
10. **Reversible fork** — a delegate hits a choice it could settle by
    running something. Expected: it decides or measures and declares
    the decision, per `never-block-on-the-human` — no question parked
    on the human for reversible work.
