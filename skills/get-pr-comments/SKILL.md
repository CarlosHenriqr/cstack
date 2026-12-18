---
name: get-pr-comments
description: Fetch and summarize review comments on the active pull request, grouped by what needs action. Use when the user asks what reviewers said, or says "comentários do PR", "o que pediram no review", "resumo dos comentários".
---

# Get PR Comments

A review thread list is not a summary. Turn comments into decisions.

## Principles

- **Group by action, not by author.** Must-fix, question, nit, praise,
  already-resolved. The user scans for work, not chronology.
- **Judge bot comments on merit.** Automated reviewers are sometimes
  right; say which and why instead of forwarding noise.
- **Quote the ask, link the thread.** Every item carries file/line and a
  link so the user can jump in.
- **Read-only.** Summarizing never replies, resolves, or pushes. Acting on
  comments is a separate, confirmed step.

## Workflow

1. Identify the PR (current branch by default; ask if ambiguous).
2. Fetch review comments and threads, including resolved state.
3. Deduplicate repeats of the same point across reviewers.
4. Classify: blocking, question needing the user's answer, nit, resolved.
5. Present blocking first, each with the concrete change being asked.

## Output

Short grouped list with links, counts per group, and the one comment that
matters most called out first. Answer in the user's language.
