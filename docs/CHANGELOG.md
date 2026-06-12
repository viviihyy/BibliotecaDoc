# CHANGELOG — Sistema de Biblioteca

## [1.0.4] — 2025-06-10
### Corrigido
- Função de devolução não atualizava o status do usuário
  quando o livro informado já estava disponível.
  Impacto: usuário ficava bloqueado permanentemente de
  fazer novos empréstimos mesmo sem livro em mãos.

## [1.0.3] — 2025-05-28
### Alterado
- Adicionada validação de limite de empréstimos por usuário
  na função de empréstimo. Antes, um mesmo usuário podia
  emprestar múltiplos livros simultaneamente.
  Impacto: melhora na integridade dos dados de usuário.

## [1.0.2] — 2025-05-10
### Adicionado
- Criação automática dos arquivos d.txt e u.txt com dados
  iniciais caso não existam ao iniciar o sistema.
  Impacto: elimina erro de arquivo não encontrado na
  primeira execução em ambiente limpo.