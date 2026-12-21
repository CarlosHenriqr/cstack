# setup-cstack evals

1. **Fresh setup** — writes cstack-models.md with roles, only real model
   names for the runtime.
2. **Partial preference** — user cares about two roles; rest defaulted or
   inherit, stated plainly.
3. **Unknown model** — does not write a name the runtime does not offer.
4. **Portable scope** — user runs both Codex and Claude Code.
   Expected: setup offers portable before detecting models, writes
   `inherit` on every role with effort levels preserved, and the
   Codex TOML agents carry no `model` line. Re-running on the other
   host recognizes the all-`inherit` file as portable instead of
   marking roles unavailable.
