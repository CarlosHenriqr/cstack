# Examples

Illustrative data — never reuse as fact about another project.

## PR — alerts integration

**Title:** `feat(PROJ-123): failure alerts to the operations channel`

> ## Summary
> Integration failures only showed up in logs. Critical components now emit
> alerts with severity and correlationId to the operations channel.
>
> ## Changes
> - Alert emitter with timeout and silent fallback when no webhook is set
> - New variables `ALERTS_WEBHOOK_URL`, `ALERTS_TIMEOUT_MS`
>
> ## How to test
> - `npm test -- alerts` (executed, green)
> - Without `ALERTS_WEBHOOK_URL`, hit the test endpoint and confirm a 200
>   with no error in the log (suggested)
>
> Card: PROJ-123

## Jira — same delivery, full format

Branch, configuration with each variable detailed (purpose, default,
behavior when absent), impact per component and severity, test procedure
with the real payload and expected result, and how to find the alert in
logs by correlationId. The PR summarizes; the card enables validation.
