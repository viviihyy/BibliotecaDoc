# Documentação Técnica — API Interna do Sistema de Biblioteca
Versão: 1.0.4 | Público-alvo: Desenvolvedores

## Persistência de Dados
O sistema utiliza dois arquivos de texto como banco de dados:

**d.txt** — Repositório de livros
Formato: id;titulo;autor;disponivel
Exemplo: 1;O Alquimista;Paulo Coelho;1
Campo disponivel: 1 = disponível, 0 = emprestado

**u.txt** — Repositório de usuários
Formato: id;nome;tem_emprestimo
Campo tem_emprestimo: 1 = possui livro, 0 = livre para emprestar

---

## Interface das Funções Internas

### carregar_livros() → list[list[str]]
Lê d.txt e retorna lista de registros como listas de strings.
Retorna lista vazia se o arquivo não existir.

### salvar_livros(livros: list[list[str]]) → None
Sobrescreve d.txt com a lista de livros fornecida.
Atenção: operação destrutiva — não há rollback.

### emprestar_livro() → None
Fluxo:
1. Solicita ID do livro e ID do usuário via input
2. Valida se usuário existe em u.txt
3. Valida se usuário não possui empréstimo ativo (campo 2 == "0")
4. Valida se livro está disponível (campo 3 == "1")
5. Atualiza livro (disponivel → "0") e usuário (tem_emprestimo → "1")
6. Persiste alterações em ambos os arquivos

### devolver_livro() → None
Fluxo:
1. Solicita ID do livro e ID do usuário via input
2. Valida se livro está emprestado (campo 3 == "0")
3. Atualiza livro (disponivel → "1") e usuário (tem_emprestimo → "0")
4. Persiste alterações em ambos os arquivos

## Limitações Conhecidas
- Não há tratamento de concorrência (múltiplos acessos simultâneos)
- IDs são tratados como strings — não há validação de tipo numérico
- Não há relacionamento explícito entre qual usuário tem qual livro