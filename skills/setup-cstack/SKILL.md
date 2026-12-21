---
name: setup-cstack
description: Configure cstack for this machine — which model runs each role and panel in cstack-models.md, validated against the models the runtime actually offers, and on Codex install the cstack-agent and cstack-reviewer custom agents as TOML. Use for "setup cstack", "configurar modelos", "modelos por tarefa", "instalar agentes".
---

# Setup cstack

Match the model to the job, on purpose, in one file the mode reads.
Re-running updates it; the file is an override layer, not a requirement
— a missing line falls back to inherit.

## Principles

- **Never invent a model name.** Only write models confirmed available
  in this runtime. A config pointing at a model the user cannot use
  breaks every delegation that reads it.
- **Panels are lists.** Panel roles take comma-separated models, one
  subagent per model — list length sets the count.
- **Inherit is valid.** `inherit` runs the role on the session model;
  effort rides along as `model @level` (low/medium/high/xhigh) where
  the runtime supports it.
- **Portable is a scope.** One `~/cstack-models.md` can serve both
  Codex and Claude Code: `inherit` on every role, effort levels kept,
  roles run on each host's session model. Model slugs are host-bound
  — a file tuned on one host breaks delegation on the other.
  (Real-use catch: the maintainer's file pinned GPT slugs; moving to
  Claude Code meant rewriting it by hand because setup had no
  portable mode to offer.)

## Steps

1. **Ask the scope** — one host, or portable across Codex and Claude
   Code? Portable writes `inherit` on every role (effort levels from
   the current file or defaults preserved) and skips model detection
   and slug validation entirely. An existing all-`inherit` file is
   already portable: recognize it as such, never mark its roles as
   needing a choice. Per-host tuning still works later via a
   repo-root `cstack-models.md`, which overrides the home file.
2. **Detect available models** (one-host scope only) — enumerate what
   this runtime can dispatch to subagents. If none can be detected,
   ask the user to paste the models they have access to.
3. **Load current state** — if `cstack-models.md` exists (repo root — the repo you are
   working in, not the plugin's own repo — then home), its values are the current choices; otherwise start
   from the defaults in `cstack-models.example.md`.
4. **Map and confirm** — show every role with its current model,
   marking any whose model is not in the detected set as needing a
   choice. Ask accept-as-is or change specific roles, offering
   detected models as options. Prefer structured choices over free
   text.
5. **Validate** — every model written must be in the detected set or
   `inherit`. An unavailable choice stops the setup and asks again.
6. **Write the file** — to the same place step 3 loaded it from; on
   a fresh setup, to `~/cstack-models.md` (per-machine; a
   `cstack-models.md` in a repo root overrides it for that repo).
   Overwrite whole, so re-runs stay idempotent. One role per line:

   ```
   feature, refactoring: inherit
   bug-fix: inherit @high
   judgment, prose: inherit @high
   mechanical, verification: inherit @low
   why investigators: inherit
   why synthesizer: inherit @high
   how critics: inherit, inherit, inherit
   arena runners: inherit, inherit, inherit
   architect runners: inherit, inherit, inherit
   interrogate reviewers: inherit, inherit, inherit
   ```

7. **Install agents (Codex)** — generate
   `~/.codex/agents/cstack_agent.toml` and
   `~/.codex/agents/cstack_reviewer.toml` from `agents/cstack-agent.md`
   and `agents/cstack-reviewer.md` (name, description, markdown body
   as `developer_instructions`; model from the matching role line, or
   omit the line entirely when the role is `inherit` (portable
   scope always omits it)). Markdown is the source of truth — regenerate,
   never hand-edit the TOML. Claude Code loads `agents/*.md` from the
   plugin directly; nothing to install.
8. **Confirm** — show the file, say it applies to new sessions, and
   that re-running this skill updates it.

Answer in the language the user asked in.
