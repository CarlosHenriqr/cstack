---
name: investigar-bug
description: Investigar um bug até a causa raiz antes de corrigir. Use quando algo está quebrando, retornando erro ou se comportando diferente do esperado.
---

# Investigar bug

Não corrija nada antes de saber a causa. Chute com código em cima vira dois bugs.

1. **Reproduza.** Rode o caminho que quebra e capture o erro exato: mensagem,
   stack trace, entrada que dispara. Se não reproduz, diga isso e peça o
   passo que falta — não invente.
2. **Isole.** Reduza até o menor caso que ainda quebra. Leia o código desse
   caminho de ponta a ponta antes de opinar.
3. **Hipótese única.** Escreva uma frase: "quebra porque X". Teste a hipótese
   com um log, um teste ou uma leitura direcionada. Se cair, volte ao passo 2.
4. **Corrija a causa, não o sintoma.** A menor mudança que elimina a causa,
   sem refatorar o entorno.
5. **Prove.** Rode a reprodução de novo (tem que passar) e os testes vizinhos
   (não pode quebrar o resto). Mostre a saída dos dois.

Entregue: causa raiz em uma frase, o diff, e a evidência de que resolveu.
