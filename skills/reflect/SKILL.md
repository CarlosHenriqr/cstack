---
name: reflect
description: Mine the current session for lessons worth keeping — corrections, repeated failures, and decisions that should change future behavior — and route each one to the skill, check, or instruction file that owns it. Use when the user says "reflect", "o que aprendemos nessa sessão", "vira regra", "transforma isso em regra", or at the close of a session that produced corrections.
---

# Reflect

A session that taught something should not have to teach it twice.
Reflect turns what happened here into proposed rules — proposed, not
applied. Adapted from pstack's reflect, with credit, in cstack's words.

## Principles

- **Keep only what lasts.** A finding earns a place if it will still
  hold in six months and would change a future agent's behavior.
  One-off facts, names, hashes, versions, and dates drift; reject them.
- **Route to the owner.** Each accepted finding goes to the skill the
  session actually used, or to a check, invariant, or instruction file
  when structure can enforce it. Prose is the last resort, not the
  first (`encode-lessons-in-structure`).
- **Approval before editing.** Reflect proposes; the user accepts,
  cuts, or parks. Nothing is edited, committed, or published by this
  skill on its own.
- **Never edit a plugin cache.** Installed copies under a host's plugin
  cache are build output. Edit the source repository the user owns,
  or hand over the exact change for them to apply.
- **Sanitize work context.** Findings from a work session carry the
  lesson, never client names, internal endpoints, secrets, or card
  details.

## Steps

Copy into the todolist; skipped steps stay with `skip: <reason>`.

1. **Mine this session** — corrections the user made, failures that
   repeated, review comments, decisions with reasons, and places the
   agent guessed wrong. This session only; older transcripts enter
   only when the user asks for them.
2. **Filter** — keep findings that pass both tests: still true in six
   months, and behavior-changing. Everything else is named and dropped,
   not silently forgotten.
3. **Route each finding** — name its destination explicitly: the skill
   used in this session, a principle leaf, an invariant or test, the
   project's instruction file, or the user's model config. State the
   host when it matters: a cstack skill change lands in the my-skills
   source repo and reaches Codex and Claude Code on the next plugin
   update; a personal skill lands in `~/.agents/skills/` for Codex or
   `~/.claude/skills/` for Claude Code.
4. **Present three lists** — **Accepted** candidates ready to apply,
   **Rejected** with the reason each failed the filter, **Backlog**
   for findings that need more evidence or a later decision. Each
   accepted item shows the exact change it proposes.
5. **Wait for approval** — apply only what the user accepts, through
   the normal path for that destination (a version bump with
   `CHANGES.md` for cstack, a check plus its proof for invariants).
   Reflect itself never publishes.

Answer in the user's language.
