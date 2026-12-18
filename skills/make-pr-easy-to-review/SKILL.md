---
name: make-pr-easy-to-review
description: Prepare a pull request for review without changing behavior — clean noisy history, sharpen the description, add reviewer guidance, split what should be split. Use before requesting review, or when the user says "prepara o PR", "facilita o review", "PR fácil de revisar".
---

# Make PR Easy to Review

Reviewers read what is cheap to read. Make the right thing cheap.

## Principles

- **Behavior does not change.** This is presentation: history, description,
  order, guidance. Code changes belong to `unslop` or a fix.
- **One story per PR.** If the diff tells two stories, propose the split
  and where the seam is.
- **Guide the reviewer.** Say where to start, what is mechanical, what
  deserves scrutiny, and what is out of scope.
- **Description from evidence.** Reuse `document-delivery` for the text;
  never claim tests that did not run.

## Workflow

1. Read the full diff and commit list as a reviewer would.
2. Flag noise: formatting churn, unrelated files, giant mechanical moves
   mixed with logic. Propose cleanup; confirm before rewriting history.
3. Order commits so the story reads top-down when history is rewritten.
4. Write or sharpen the description with reviewer guidance.
5. Check size: if review would take over ~30 minutes, propose splitting.

## Output

What was cleaned or proposed, the reviewer guidance added, and anything
left as-is with the reason. Answer in the user's language.
