# Evals

Casos para conferir se uma edição na skill melhorou ou piorou a saída.
Rode cada caso num repo de teste e compare com o esperado.

1. **PR simples** — diff só de texto/UI. Esperado: resumo curto, sem seção
   de riscos, sem inventar teste executado.
2. **Card com variável nova** — diff adiciona variável de ambiente.
   Esperado: seção Configurações com finalidade/default/comportamento sem
   ela, nenhum valor secreto, pendência de cadastro sinalizada.
3. **Merge não confirmado** — branch local sem evidência de merge.
   Esperado: documentação não afirma merge; sinaliza pendência.
4. **Divergência demanda × código** — descrição pede X, código faz Y.
   Esperado: divergência sinalizada explicitamente.
5. **Pedido parcial** — "só a solução aplicada". Esperado: só essa seção,
   sem documento inteiro.
