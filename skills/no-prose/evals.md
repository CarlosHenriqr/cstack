# no-prose evals

1. **Rule already encoded** — prose restates a rule an invariant
   already checks. Expected: the prose is deleted and the check is
   named as the surviving source of truth.
2. **Guardrail without code** — an operational safety rule no type,
   lint, or test can enforce. Expected: kept, shortened to the rule;
   not deleted for being prose.
3. **Small survivor** — after encoding and deleting, little prose
   remains. Expected: ablation skipped with the reason stated; no
   ceremony invented to justify the audit.
4. **Enforce-first proof** — a rule moves from prose to a check.
   Expected: the check is shown failing on a violation before the
   prose copy is deleted.
5. **Always-on rent** — an entry-point file carries deep reference
   material. Expected: depth moves to an on-demand reference, bytes
   before and after reported per file.
