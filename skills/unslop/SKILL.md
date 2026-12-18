---
name: unslop
description: Cleanup pass after implementing. Shrinks and simplifies a diff without changing behavior — dead code, vague names, duplicated logic, leftover scaffolding. Use before opening a PR or when a change feels heavier than the problem. Also triggers on "limpar o código", "simplificar", "tirar o excesso", "revisar antes do PR".
---

# Unslop

The best diff is the smallest one that tells the truth. This pass removes
weight; it never adds features.

## Principles

- **Behavior does not change.** Same inputs, same outputs, same errors.
  If behavior must change, that is a different task.
- **Delete before rewriting.** Dead code, unused imports, commented-out
  blocks, debug leftovers, scaffolding from exploration.
- **Names say what things do.** Rename what lies or mumbles; keep names
  the codebase already uses.
- **Duplication pays rent or leaves.** Extract only when the copy is real
  and the abstraction is smaller than the copies.
- **Prove it after.** Tests green before and after, shown both times.

## Workflow

1. **Read the whole diff first.** Understand what the change is trying to
   say before touching a line.
2. **Run the tests.** Green baseline, recorded.
3. **Cut.** Dead code, leftovers, needless indirection, comments that
   repeat the code.
4. **Simplify.** Flatten nesting, merge duplicate branches, replace
   clever with clear.
5. **Rename.** Only where the current name misleads.
6. **Run the tests again.** Same green. Show the diff size before/after.

## Output

What was removed or simplified and why, tests before/after, and anything
suspicious left untouched on purpose. If nothing needed cutting, say so
plainly instead of inventing churn.

Answer in the language the user asked in.
