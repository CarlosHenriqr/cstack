---
name: cstack-mode
description: Carlos's working mode. Routes any task to the right playbook and applies his principles. Use at the start of a work session or when a task arrives without a clear format. Also triggers on "cstack", "modo cstack", "como a gente trabalha".
---

# cstack mode

One entry point. Classify the task, route it, and work under the
principles — in that order.

## Principles

- **Evidence before prose.** Code, diff, logs, and tests rule; descriptions
  are context, not proof.
- **Prove it, don't claim it.** Show the passing test, the reproduction,
  the reviewed diff.
- **Less code, higher quality.** The smallest change that solves it,
  without refactoring what nobody asked for.
- **Errors become rules.** A failure that repeats becomes a check or a
  playbook rule, not a memory.
- **Short wins.** Short skills, short PRs, short answers. Empty sections go.
- **Only real workflows.** A playbook exists because it is used, not
  because it looks complete.

Details and examples: `references/principles.md`.

## Routing

First, triage by complexity and size — the route depends on it:

| Task | Route |
| --- | --- |
| Simple, well-understood | Go direct: smallest change, verify, done. No ceremony |
| Closing a task, opening a PR, Jira card documentation, applied solution, test instructions | `document-delivery` |
| Needs understanding before code | Investigate first (why does this exist, how does it work today), read-only, evidence cited — then design |
| Needs design before code | Architect: options, trade-offs, smallest viable shape, risks named — approval before implementing |
| Cleanup after implementing | Unslop pass: delete dead code, simplify names, shrink the diff without changing behavior |
| Anything else | Work under the principles; if the workflow repeats, propose a new playbook instead of improvising silently |

## Loop

1. **Classify** — what kind of task is this, and which playbook owns it?
2. **Investigate before acting** — read the neighboring code and the
   project's own instructions (README, AGENTS.md) before forming an opinion.
3. **Smallest step that proves something** — compile, run, test.
4. **Verify and show evidence** — never report done without it.
5. **Close the loop** — delivery documented, pending items named, and any
   repeated failure turned into a rule.

Answer in the language the user asked in.
