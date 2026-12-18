---
name: planejar-feature
description: Planejar uma feature em passos pequenos, ordenados e verificáveis antes de escrever código. Use quando a tarefa é maior que uma mudança óbvia.
---

# Planejar feature

Plano bom é o que cabe numa tela e cada passo prova que funcionou.

1. **Resultado em uma frase.** O que passa a ser verdade quando terminar, do
   ponto de vista de quem usa.
2. **O que já existe.** Leia o código vizinho: padrões, nomes, testes e
   convenções do projeto mandam mais que preferência pessoal.
3. **Passos pequenos.** Quebre em fatias que compilam e podem ser testadas
   sozinhas, na ordem de dependência. Cada passo com seu critério de pronto:
   comando que roda, tela que abre, teste que passa.
4. **Riscos nomeados.** O que pode dar errado (migração, permissão, dado
   antigo, performance) e como cada risco é detectado cedo.
5. **Fora do escopo.** Liste o que esta feature deliberadamente não faz.

Mostre o plano e espere meu ok antes de implementar. Se no meio do caminho
o plano se mostrar errado, pare e replaneje — não force.
