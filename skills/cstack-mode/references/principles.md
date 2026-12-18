# Principles, with teeth

- **Evidence before prose.** If the card says X and the code does Y, the
  code wins and the divergence gets flagged, not hidden.
- **Prove it, don't claim it.** "Fixed" means the reproduction passes and
  neighboring tests still pass — with output shown.
- **Less code, higher quality.** Deleting beats adding. A new abstraction
  must pay for itself in the same change.
- **Errors become rules.** Same mistake twice: add the check, the test, or
  the playbook line. "Remember this" is not a fix.
- **Short wins.** If a section, skill, or answer can be cut without losing
  a decision, cut it.
- **Only real workflows.** Playbooks are compiled from practice. A
  hypothetical workflow stays out until it has been run by hand.

## Absorbed from pstack (with credit)

Principles learned from Lauren Tan's pstack, restated in our words:

- **Fix root causes** — trace the symptom to the first place the system
  went wrong; a guard is a fix only when the state it handles is legitimate.
- **Subtract before you add** — remove dead weight first, then build on
  the simpler base.
- **Sequence verifiable units** — break multi-step work into small units
  that each end in a check; verify before the next.
- **Test behavior, not implementation** — assert what users can observe.
- **Encode lessons in structure** — a rule repeated twice becomes a lint,
  a check, or a script, not more prose.
- **Boundary discipline** — guards at system boundaries; trust internal
  types; keep business logic pure.
