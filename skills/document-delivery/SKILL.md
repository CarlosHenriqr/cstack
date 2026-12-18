---
name: document-delivery
description: Document a delivery from code and Git evidence, in two formats — a short pull request description and full Jira card documentation (applied solution, technical data, test instructions). Use when closing a task, opening a PR, or preparing a card for validation. Also triggers on "documentação Jira", "solução aplicada", "dados técnicos", "instruções de teste", "descrição do PR".
---

# Document delivery

One investigation, two formats. The PR convinces the reviewer; the card
lets someone else validate. Never write both with the same text.
Write the output in the language of the card/PR (default: the user's).

## Principles

- **Evidence before prose.** Code, diff, config, and Git history rule; the
  task description is context, not proof.
- **Do not invent.** Endpoints, variables, merges, executed tests, and
  environment configuration only enter with evidence or explicit
  confirmation.
- **Classify.** Confirmed goes as fact; pending goes marked as pending; a
  suggested scenario never becomes "tested".
- **Read-only.** Documenting does not change code, commit, deploy, or run
  migrations.
- **Secrets are not documented.** A variable's name and purpose, yes; its
  value, token, password, or webhook, never.
- **Short wins.** Empty sections go. Generic claims without evidence go.
- **Identifiers verbatim.** Commit hashes, card keys, branch names and
  versions are copied exactly from the evidence and checked whole
  before delivering — a full hash is 40 characters. A truncated
  identifier breaks lookup and traceability later. (Real-use catch,
  v0.15.1 documented with a 39-character hash.)

## Routing

| Request | Format | Reference |
| --- | --- | --- |
| "PR description", "open the PR" | Short PR | `references/pull-request.md` |
| "Jira documentation", "applied solution", "technical data", "test instructions" | Full card | `references/jira.md` |
| Both | Investigate once, generate both | both |

Asked for a single section only? Deliver only that section.

## Investigation (shared)

1. **Project** — README, AGENTS.md, dependency manifest, structure.
   Respect the project's own instructions.
2. **Git** — current branch, `git status`, staged and unstaged diff, recent
   log. Current branch is not target branch; merge only with evidence.
   Never discard the user's pre-existing changes.
3. **Implementation** — follow the diff into related files: routes,
   services, components, jobs, migrations, variables, integrations,
   validations, fallbacks. The diff alone rarely tells the whole story.
4. **Pending items** — what the repo cannot answer (manual configuration,
   registration, secret, webhook, merge confirmation). Indispensable: ask.
   Complementary: document and flag it.

Evidence details, APIs, database, integrations: `references/evidence.md`.

## Output

Paste-ready text in the requested format's template
(`assets/templates/pull-request.md` or `assets/templates/jira.md`),
adapted to the implementation — a template is a starting point, not a form.
Divergence between the described task and the code: flag it, do not hide it.
