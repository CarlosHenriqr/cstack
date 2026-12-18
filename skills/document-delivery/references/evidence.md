# Evidence and limits

## Sources, in order of trust

1. Changed code and related code
2. Project configuration (`.env.example`, environment validation, Docker)
3. Existing automated tests
4. Git history
5. Internal repo documentation
6. The user's description

Old comments and stale documentation do not prove current behavior without
checking the code.

## Classification

- **Confirmed** — proven by code, config, Git, or explicit confirmation.
  Goes as fact.
- **Pending confirmation** — depends on external access or a human decision
  (registered secret, created webhook, merge, manual registration). Goes
  marked, never as done.
- **Suggested** — test scenario derived from analysis, not executed.

## APIs

Document method, route, authentication, authorization, parameters,
headers, body, validations, and success/error responses — from schema,
DTO, Swagger/OpenAPI, or tests. An invented payload is worse than none.

## Database and migrations

Investigate migrations, schema, models, indexes, and constraints.
Migration need only with evidence; in doubt, "pending confirmation".
Never run migrations while documenting.

## Integrations

Service, purpose, flow, timeout, retries, fallback, and what happens when
the service is down. Never claim an external service is operational
without confirmation.

## Limits

Read-only: no checkout, reset, stash, merge, commit, push, deploy, or
environment changes. Fixes and implementation are separate requests.
