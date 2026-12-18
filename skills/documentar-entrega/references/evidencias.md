# Evidências e limites

## Fontes, em ordem de confiança

1. Código alterado e código relacionado
2. Configurações do projeto (`.env.example`, validação de ambiente, Docker)
3. Testes automatizados existentes
4. Histórico Git
5. Documentação interna do repo
6. Descrição fornecida pelo usuário

Comentário antigo e documentação desatualizada não provam comportamento
atual sem conferir o código.

## Classificação

- **Confirmado** — provado por código, config, Git ou confirmação explícita.
  Vai como fato.
- **Pendente de confirmação** — depende de acesso externo ou decisão humana
  (secret cadastrado, webhook criado, merge, cadastro manual). Vai marcado,
  nunca como concluído.
- **Sugerido** — cenário de teste derivado da análise, não executado.

## APIs

Documente método, rota, autenticação, autorização, parâmetros, headers,
body, validações e respostas de sucesso e erro — a partir de schema, DTO,
Swagger/OpenAPI ou teste. Payload inventado é pior que payload ausente.

## Banco e migrations

Investigue migrations, schema, models, índices e constraints. Necessidade
de migration só com evidência; na dúvida, "pendente de confirmação".
Nunca execute migration documentando.

## Integrações

Serviço, finalidade, fluxo, timeout, retentativa, fallback e o que acontece
quando o serviço cai. Não afirme que serviço externo está operacional sem
confirmação.

## Limites

Somente leitura: sem checkout, reset, stash, merge, commit, push, deploy ou
alteração de ambiente. Correção e implementação são pedidos separados.
