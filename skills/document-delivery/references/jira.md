# Jira card documentation

The reader is a developer or tester validating without knowing the
implementation. Complete enough to reproduce, without becoming a report.

## Structure

1. **Branch** — exact name; target and merge only with evidence.
2. **Configuration** — new variables (name, purpose, required or optional,
   default, behavior when absent, environment), admin panel settings,
   integrations, queues and crons. Never secret values. Never claim an
   external configuration was applied without confirmation.
3. **Impact** — affected features and modules, business rules, before/after
   behavior, errors and fallbacks, database and migrations
   (yes / no / pending confirmation), new logs.
4. **Test instructions** — the most practical section: prerequisites,
   numbered procedure (screen, endpoint, method, payload, data), expected
   result per scenario, and negative/edge scenarios (invalid input, missing
   data, integration failure, permissions).
5. **Logs and diagnostics** — only when useful: where to look, correlation
   ID, query. Do not invent log group or service names.

## Rules

- Always specific: "performance improvements" without evidence does not go in.
- A scenario derived from analysis is a validation instruction, not an
  executed test.
- Conditional sections: no integration, no integration section; no new
  variable, no variable list.
