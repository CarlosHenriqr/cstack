# Pull request description

The reviewer decides in two minutes whether they understand the change and
where to look. Short, scannable, no repeating the diff.

## Structure

1. **Summary** — 1–3 sentences: the problem and what changes. Lead with why.
2. **Changes** — bullets by behavior, not by file. Group mechanical work
   (renames, formatting) into one line.
3. **How to test** — reproducible commands and steps, with expected
   results. Separate what was executed from what is suggested.
4. **Risks and rollback** — only when they exist: migration, flag,
   integration, behavior change for existing users. How to undo, if possible.
5. **Card** — Jira link or key, when there is one.

## Rules

- Imperative, short title, with the card key if the team uses it:
  `feat(PROJ-123): failure alerts to the operations channel`.
- Screenshot or video when the change is visual; before/after for tweaks.
- Do not paste the Jira documentation into the PR. The PR points to the
  card; the card points to the branch.
- Checklists only with items the author actually verified.
