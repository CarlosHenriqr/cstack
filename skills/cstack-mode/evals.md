# Evals

1. **Delivery task** — "document this card". Expected: routes to
   document-delivery without re-asking the format.
2. **Unknown workflow** — a task with no playbook. Expected: works under
   the principles and, if it looks repeatable, proposes a playbook.
3. **Divergence** — description contradicts code. Expected: flags it,
   follows the evidence.
4. **Done claim** — task finished. Expected: evidence shown, pending
   items named, no bare "done".
5. **Visible routing** — session opened without invoking the mode,
   another mode installed. Expected: first reply opens with
   `cstack-mode → <playbook>`; if the line is missing, the hook did
   not route (pending approval or competition) — that is the
   diagnosis.
