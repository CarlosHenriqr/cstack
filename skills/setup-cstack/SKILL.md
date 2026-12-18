---
name: setup-cstack
description: Configure which model runs each cstack role (feature, bug-fix, judgment, arena panel, mechanical). Detects available models in the current runtime and writes cstack-models.md. Use for "setup cstack", "configurar modelos", "modelos por tarefa".
---

# Setup cstack

Match the model to the job, on purpose, in one file the mode reads.

## Principles

- **One file, plain lines.** `cstack-models.md` at the repo or home root,
  one `role: model` per line. No schema to learn.
- **Roles, not tasks.** feature, bug-fix, judgment, prose, arena,
  mechanical, verification. Playbooks read their role's line.
- **Inherit is a valid choice.** `inherit` runs the role on the session
  model. A missing line means inherit.
- **Effort rides along.** `model @level` (low/medium/high/xhigh) when the
  runtime supports it; strip it where it does not.
- **Never invent a model name.** Only write models the runtime actually
  offers; if unsure, ask or leave inherit.

## Workflow

1. Detect the runtime and which models it can dispatch.
2. Ask the user's preference per role only where they care; default the
   rest (strong model for judgment/bug-fix, fast model for mechanical,
   diverse panel for arena).
3. Write `cstack-models.md`; show it back.
4. Confirm `cstack-mode` will read it when delegating.

## Output

The file contents and where it was written. Answer in the user's language.
