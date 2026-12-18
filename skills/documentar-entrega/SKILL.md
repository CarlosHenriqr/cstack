---
name: documentar-entrega
description: Documentar uma entrega a partir de evidências do código e do Git, em dois formatos — descrição curta de pull request e documentação completa de card do Jira (solução aplicada, dados técnicos, instruções de teste). Use ao fechar uma tarefa, abrir PR ou preparar um card para validação.
---

# Documentar entrega

Uma investigação, dois formatos. O PR convence quem revisa; o card permite
que outra pessoa valide. Nunca escreva os dois com o mesmo texto.

## Princípios

- **Evidência antes de prosa.** Código, diff, config e histórico Git mandam;
  a descrição da demanda é contexto, não prova.
- **Não invente.** Endpoint, variável, merge, teste executado e configuração
  em ambiente só entram com evidência ou confirmação explícita.
- **Classifique.** Confirmado vai como fato; pendente vai marcado como
  pendente; cenário sugerido nunca vira "testado".
- **Somente leitura.** Documentar não altera código, não commita, não faz
  deploy, não roda migration.
- **Segredo não documenta.** Nome e finalidade de variável sim; valor, token,
  senha e webhook nunca.
- **Curto vence.** Seção vazia sai. Frase genérica sem evidência sai.

## Roteamento

| Pedido | Formato | Referência |
| --- | --- | --- |
| "descrição do PR", "abre o PR" | PR curto | `references/pull-request.md` |
| "documentação Jira", "solução aplicada", "dados técnicos", "instruções de teste" | Card completo | `references/jira.md` |
| Os dois | Investigue uma vez, gere os dois | ambas |

Se pedirem só uma seção (só solução aplicada, só dados técnicos), entregue
só ela.

## Investigação (compartilhada)

1. **Projeto** — README, AGENTS.md, manifesto de dependências, estrutura.
   Respeite as instruções do projeto.
2. **Git** — branch atual, `git status`, diff staged e unstaged, log
   recente. Branch atual não é branch de destino; merge só com evidência.
   Não descarte alteração preexistente do usuário.
3. **Implementação** — siga o diff até os arquivos relacionados: rotas,
   services, componentes, jobs, migrations, variáveis, integrações,
   validações, fallbacks. Diff sozinho raramente conta a história toda.
4. **Pendências** — o que o repo não responde (configuração manual, cadastro,
   secret, webhook, confirmação de merge). Indispensável: pergunte.
   Complementar: documente e sinalize.

Detalhes de evidência, APIs, banco e integrações: `references/evidencias.md`.

## Saída

Texto pronto pra colar, no template do formato pedido
(`assets/templates/pull-request.md` ou `assets/templates/jira.md`),
adaptado à implementação — template é ponto de partida, não formulário.
Divergência entre a demanda descrita e o código: sinalize, não esconda.
