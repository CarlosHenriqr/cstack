# Exemplos

Dados ilustrativos — nunca reutilize como fato de outro projeto.

## PR — integração de alertas

**Título:** `feat(PROJ-123): alertas de falha no canal de operações`

> ## Resumo
> Falhas de integração só apareciam no log. Agora os componentes críticos
> emitem alerta com severidade e correlationId para o canal de operações.
>
> ## Mudanças
> - Emissor de alertas com timeout e fallback silencioso sem webhook
> - Novas variáveis `ALERTS_WEBHOOK_URL`, `ALERTS_TIMEOUT_MS`
>
> ## Como testar
> - `npm test -- alerts` (executado, verde)
> - Sem `ALERTS_WEBHOOK_URL`, disparar o endpoint de teste e confirmar
>   resposta 200 sem erro no log (sugerido)
>
> Card: PROJ-123

## Jira — mesma entrega, formato completo

Branch, configurações com cada variável detalhada (finalidade, default,
comportamento sem ela), impacto por componente e severidade, procedimento
de teste com payload real e resultado esperado, e como localizar o alerta
nos logs pelo correlationId. O PR resume; o card permite validar.
