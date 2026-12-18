# Documentação de card do Jira

Quem lê é dev ou tester validando sem conhecer a implementação.
Completa o bastante pra reproduzir, sem virar relatório.

## Estrutura

1. **Branch** — nome exato; destino e merge só com evidência.
2. **Configurações** — variáveis novas (nome, finalidade, obrigatória ou
   opcional, default, comportamento sem ela, ambiente), painel
   administrativo, integrações, filas e crons. Nunca valores secretos.
   Não afirme que configuração externa foi aplicada sem confirmação.
3. **Impacto** — funcionalidades e módulos afetados, regra de negócio,
   comportamento antes/depois, erros e fallbacks, banco e migrations
   (sim / não / pendente de confirmação), logs novos.
4. **Instruções para teste** — a seção mais prática:
   pré-requisitos, procedimento numerado (tela, endpoint, método, payload,
   dados), resultado esperado por cenário e cenários negativos/de borda
   (entrada inválida, ausência de dados, falha de integração, permissão).
5. **Logs e diagnóstico** — só quando útil: onde olhar, identificador de
   correlação, query. Não invente nome de log group nem de serviço.

## Regras

- Específico sempre: "melhorias de performance" sem evidência não entra.
- Cenário derivado da análise é instrução de validação, não teste executado.
- Seções condicionais: sem integração, sem seção de integração; sem
  variável nova, sem lista de variáveis.
