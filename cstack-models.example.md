# cstack models — copy to cstack-models.md and edit
# One role per line: role: model [@effort]. Missing line or "inherit"
# means the session model. Only use model names your runtime offers.
# Panel roles are lists: one subagent per model, length sets the count.
# This all-inherit file is the portable config: it serves Codex and
# Claude Code alike, roles running on each host's session model with
# effort levels kept. Pin model slugs only if the file serves one host.

feature, refactoring: inherit
bug-fix: inherit @high
judgment, prose: inherit @high
mechanical, verification: inherit @low
why investigators: inherit
why synthesizer: inherit @high
how critics: inherit, inherit, inherit
arena runners: inherit, inherit, inherit
architect runners: inherit, inherit, inherit
interrogate reviewers: inherit, inherit, inherit
