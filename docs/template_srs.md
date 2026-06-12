# Documentação do Sistema de Biblioteca
Versão: 1.0.4 | Status: Produção | Autor: [nome] | Data: [data]

## 1. Requisitos
### Funcionais
- RF01: Listar livros com status de disponibilidade
- RF02: Registrar empréstimo de livro para usuário
- RF03: Registrar devolução de livro por usuário

### Não Funcionais
- RNF01: Persistência em arquivos de texto (.txt)
- RNF02: Limite de 1 empréstimo ativo por usuário

## 2. Design da Arquitetura
### Módulos
| Módulo | Responsabilidade |
|---|---|
| inicializar_dados() | Cria arquivos de dados se não existirem |
| carregar_livros() | Lê e retorna lista de livros do arquivo |
| salvar_livros() | Persiste lista de livros no arquivo |
| listar_livros() | Exibe livros com status formatado |
| emprestar_livro() | Valida e registra empréstimo |
| devolver_livro() | Valida e registra devolução |

## 3. Fluxo de Dados
Arquivo d.txt → carregar_livros() → [operação] → salvar_livros() → Arquivo d.txt
Arquivo u.txt → [leitura inline] → [operação] → [escrita inline] → Arquivo u.txt

### Formato dos arquivos
- d.txt: id;titulo;autor;disponivel(1/0)
- u.txt: id;nome;tem_emprestimo(1/0)