# Descrição de pull request

O revisor decide em dois minutos se entende a mudança e onde olhar.
Curto, escaneável, sem repetir o diff.

## Estrutura

1. **Resumo** — 1 a 3 frases: o problema e o que muda. Comece pelo porquê.
2. **Mudanças** — bullets por comportamento, não por arquivo. Agrupe o que
   é mecânico (rename, formatação) numa linha só.
3. **Como testar** — comandos e passos reproduzíveis, com resultado
   esperado. Separe o que foi executado do que é sugestão.
4. **Riscos e rollback** — só quando existe: migration, flag, integração,
   comportamento que muda pra quem já usa. Como desfazer, se der.
5. **Card** — link ou código do Jira, quando houver.

## Regras

- Título no imperativo, curto, com o código do card se o time usa:
  `feat(PROJ-123): alertas de falha no canal de operações`.
- Screenshot ou vídeo quando a mudança é visual; antes/depois se for ajuste.
- Não cole a documentação do Jira no PR. PR aponta pro card; card aponta
  pra branch.
- Checklist só com itens que o autor realmente conferiu.
