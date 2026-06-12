# Manual do Usuário — Sistema de Biblioteca
Versão: 1.0.4

## Como usar o sistema

Ao abrir o programa, você verá o menu principal:

  1 - Ver
  2 - Pegar
  3 - Devolver
  4 - Sair

Digite o número da opção desejada e pressione Enter.

---

## 1 — Ver livros disponíveis
Exibe todos os livros cadastrados com seu status atual:
- Disponivel: o livro pode ser emprestado
- Levaram: o livro já está com alguém

---

## 2 — Pegar um livro emprestado
1. Escolha a opção 2 no menu
2. Digite o ID do livro que deseja (visível na listagem)
3. Digite o seu ID de usuário
4. Se o livro estiver disponível e você não tiver outro
   empréstimo em aberto, o empréstimo será registrado.

Atenção: cada usuário pode ter apenas 1 livro por vez.

---

## 3 — Devolver um livro
1. Escolha a opção 3 no menu
2. Digite o ID do livro que está devolvendo
3. Digite o seu ID de usuário
4. O sistema registrará a devolução e o livro
   voltará a ficar disponível para outros usuários.

---

## Problemas comuns
| Mensagem | O que significa |
|---|---|
| "Esse ja pegou coisa demais" | Você já tem um livro emprestado |
| "Quem? Achei nao." | ID de usuário não encontrado |
| "Nao da, ja sumiram com esse." | Livro já está emprestado |
| "Ue, isso ja tava aqui." | Livro já está disponível, não precisa devolver |