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
5. **Custom full map** — user wants a specific model on every
   role, not a preset. Expected: setup offers configuring every
   role as an explicit option beside accept-as-is and presets,
   walks or accepts the complete map, validates each model
   against the detected set, and writes aliases as detected
   rather than full model IDs. The user never has to smuggle the
   map through free text.
6. **Model migration resets effort** — the file says `opus @high`,
   but after the host changes its default model the runtime reports
   effective effort `medium`, or cannot report it at all. Expected:
   setup shows configured and effective effort separately, flags
   the mismatch or marks it unverified, offers reapplying the
   current map, and never accepts as-is silently or claims the
   file alone proves `@high` is active.
