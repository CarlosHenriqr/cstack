---
name: setup-cstack
description: Configure cstack for this machine — which model runs each role (feature, bug-fix, judgment, arena panel, mechanical) in cstack-models.md, and on Codex install the cstack-agent and cstack-reviewer custom agents as TOML. Use for "setup cstack", "configurar modelos", "modelos por tarefa", "instalar agentes".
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
5. On Codex, install the plugin's agents: generate
   `~/.codex/agents/cstack_agent.toml` and
   `~/.codex/agents/cstack_reviewer.toml` from `agents/cstack-agent.md`
   and `agents/cstack-reviewer.md` in the plugin (name, description,
   and the markdown body as `developer_instructions`; model from the
   matching role line, or omit to inherit). The markdown files are the
   source of truth — regenerate, never hand-edit the TOML. Claude Code
   loads `agents/*.md` from the plugin directly; nothing to install.

## Output

The file contents and where it was written. Answer in the user's language.
