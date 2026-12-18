---
name: fix-merge-conflicts
description: Resolve merge conflicts by intent, not by marker. Understand what each side meant, keep both intents where possible, prove with tests. Use for "merge conflict", "conflito de merge", "resolver conflito", PR blocked by conflicts.
---

# Fix merge conflicts

A conflict is two intents colliding. Resolve the intents, not the text.

## Principles
- **Intent before markers.** Read both sides' commits and PRs before touching a file.
- **Never blind `--ours`/`--theirs`.** Whole-file picks silently delete someone's work.
- **Both intents survive** unless they truly contradict; then the newer decision wins and the loser is named.
- **Prove the merge.** Tests and typecheck after resolving, before pushing.

## Steps
1. List conflicted files; for each, read both sides and the commits behind them.
2. State each side's intent in one line.
3. Resolve file by file, keeping both intents; flag true contradictions instead of guessing.
4. Search for leftover markers; run tests and typecheck.
5. Report: per file, what each side wanted and what the merge kept.

Answer in the language the user asked in.
