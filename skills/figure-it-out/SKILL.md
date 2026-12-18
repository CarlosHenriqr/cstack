---
name: figure-it-out
description: Design an auditable playbook when no narrower one fits — large migrations, multi-part changes, work a human reviews after stepping away. Use when the user says "descobre como fazer", "migração grande", "tarefa complexa sem playbook", "figure it out".
---

# Figure It Out

When no playbook fits, write one for this task, then follow it in the open.

## Principles

- **Plan is an artifact.** Written steps, each ending in a check, kept
  where the human can audit later. Memory is not a plan.
- **Scale rigor to blast radius.** Reversible and small means light;
  irreversible or wide means checkpoints and approvals.
- **Sequence verifiable units.** Order work so each unit proves itself
  before the next builds on it.
- **Decision trail.** One line per decision: what, why, evidence.
  Future readers reconstruct the run without asking.
- **Stop conditions named upfront.** What evidence would pause or abort
  the run, decided before momentum makes it awkward.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. Restate goal, constraints, and what done looks like.
2. Map unknowns; resolve the cheap ones first (`why`, prototypes).
3. Write the task playbook: ordered units, verification per unit,
   checkpoints, stop conditions.
4. Get approval when steps are irreversible or wide.
5. Execute unit by unit, logging decisions and evidence.
6. Close with a summary a reviewer can audit against the trail.

Answer in the user's language.
