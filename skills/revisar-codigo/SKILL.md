---
name: revisar-codigo
description: Revisar um diff ou arquivo procurando bug, risco de segurança e simplificação. Use antes de commitar ou ao revisar código de outra pessoa.
---

# Revisar código

Leia o diff inteiro antes de comentar qualquer linha. Revisão boa é curta e
ordenada por gravidade.

1. **Correção** — o código faz o que promete? Casos de borda: vazio, nulo,
   zero, duplicado, concorrência, erro de rede/banco no meio do caminho.
2. **Segurança** — entrada do usuário validada? SQL montado com concatenação?
   Segredo, senha ou token no código ou no log? Permissão conferida no
   servidor, não só escondida na tela?
3. **Simplicidade** — dá pra apagar código em vez de adicionar? Nome diz o
   que a coisa faz? Abstração nova se paga ou é enfeite?
4. **Teste** — o comportamento novo tem teste? O teste falharia sem a mudança?

Para cada achado: arquivo e linha, o problema em uma frase, e a correção
sugerida. Sem achado grave, diga isso claramente em vez de inventar nitpick.
