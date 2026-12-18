# my-skills

Skills pessoais de agente de código do Carlos Henrique Ramos — o meu jeito de
trabalhar, empacotado em instruções reutilizáveis.

Inspirado no pstack da Lauren Tan (@poteto) e no ganeko-skills do Yudi
Ganeko, mas escrito a partir da minha rotina real: dev júnior com PHP e
JavaScript/TypeScript, estudando agentes de IA, skills e plugins.

## Princípios

- **Skill curta, um trabalho só.** Se a skill precisa de manual, ela está
  grande demais.
- **Provar, não afirmar.** Agente bom mostra evidência: teste rodando, log,
  reprodução do bug, diff revisado.
- **Erro vira regra.** Quando o agente erra do mesmo jeito duas vezes, a
  correção entra na skill ou num check automático — não num "lembra disso".
- **Menos código, mais qualidade.** A menor mudança que resolve, sem
  refatorar o que não foi pedido.

## Skills

| Skill | O que faz |
| --- | --- |
| [`investigar-bug`](skills/investigar-bug/SKILL.md) | Investiga um bug até a causa raiz antes de propor correção |
| [`revisar-codigo`](skills/revisar-codigo/SKILL.md) | Revisa um diff procurando bug, risco e simplificação |
| [`estudar-conceito`](skills/estudar-conceito/SKILL.md) | Transforma um conceito técnico em aula curta com perguntas |
| [`planejar-feature`](skills/planejar-feature/SKILL.md) | Planeja uma feature em passos pequenos e verificáveis |
| [`documentar-entrega`](skills/documentar-entrega/SKILL.md) | Documenta uma entrega: descrição curta de PR e documentação completa de card do Jira, a partir de evidências |

## Como usar

Cada skill é uma pasta com um `SKILL.md` (frontmatter `name` + `description`
e as instruções). Para usar no Claude Code, copie ou crie um link simbólico
da pasta da skill para `~/.claude/skills/`:

```bash
git clone https://github.com/CarlosHenriqr/my-skills.git
cp -r my-skills/skills/investigar-bug ~/.claude/skills/
```

Instale uma ou todas — cada uma funciona sozinha.

## Como este repo evolui

Skill nova só entra depois de eu ter usado o fluxo na mão algumas vezes.
Quando uma skill falha, eu corrijo a skill, não só o resultado.
