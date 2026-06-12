import os

ARQUIVO_LIVROS = "d.txt"
ARQUIVO_USUARIOS = "u.txt"

DADOS_INICIAIS_LIVROS = "1;O Alquimista;Paulo Coelho;1\n2;1984;George Orwell;0\n"
DADOS_INICIAIS_USUARIOS = "1;Joao;1\n2;Maria;0\n"


def inicializar_dados():
    """Cria os arquivos de dados com registros iniciais se não existirem."""
    if not os.path.exists(ARQUIVO_LIVROS):
        with open(ARQUIVO_LIVROS, "w") as f:
            f.write(DADOS_INICIAIS_LIVROS)
    if not os.path.exists(ARQUIVO_USUARIOS):
        with open(ARQUIVO_USUARIOS, "w") as f:
            f.write(DADOS_INICIAIS_USUARIOS)


def carregar_livros():
    """Lê d.txt e retorna lista de registros como listas de strings."""
    livros = []
    if os.path.exists(ARQUIVO_LIVROS):
        with open(ARQUIVO_LIVROS, "r") as f:
            for linha in f:
                if linha.strip():
                    livros.append(linha.strip().split(";"))
    return livros


def salvar_livros(livros):
    """Sobrescreve d.txt com a lista de livros atualizada."""
    with open(ARQUIVO_LIVROS, "w") as f:
        for livro in livros:
            f.write(";".join(livro) + "\n")


def carregar_usuarios():
    """Lê u.txt e retorna lista de registros de usuários."""
    usuarios = []
    with open(ARQUIVO_USUARIOS, "r") as f:
        for linha in f:
            if linha.strip():
                usuarios.append(linha.strip().split(";"))
    return usuarios


def salvar_usuarios(usuarios):
    """Sobrescreve u.txt com a lista de usuários atualizada."""
    with open(ARQUIVO_USUARIOS, "w") as f:
        for usuario in usuarios:
            f.write(";".join(usuario) + "\n")


def listar_livros():
    livros = carregar_livros()
    print("\n--- CATÁLOGO DE LIVROS ---")
    for livro in livros:
        status = "Disponível" if livro[3] == "1" else "Emprestado"
        print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Status: {status}")


def emprestar_livro():
    """
    Valida disponibilidade do livro e limite de empréstimo do usuário
    antes de registrar o empréstimo nos dois arquivos.
    """
    livros = carregar_livros()
    id_livro = input("ID do livro: ")
    id_usuario = input("ID do usuário: ")

    usuarios = carregar_usuarios()

    usuario_encontrado = False
    for usuario in usuarios:
        if usuario[0] == id_usuario:
            usuario_encontrado = True
            if usuario[2] == "1":
                print("Usuário já possui um empréstimo ativo.")
                return
            break

    if not usuario_encontrado:
        print("Usuário não encontrado.")
        return

    houve_mudanca = False
    for livro in livros:
        if livro[0] == id_livro:
            if livro[3] == "1":
                livro[3] = "0"
                houve_mudanca = True
                for usuario in usuarios:
                    if usuario[0] == id_usuario:
                        usuario[2] = "1"
                print("Empréstimo registrado com sucesso.")
            else:
                print("Livro indisponível — já está emprestado.")
            break

    if houve_mudanca:
        salvar_livros(livros)
        salvar_usuarios(usuarios)


def devolver_livro():
    """
    Reverte o status do livro para disponível e libera o usuário
    para novos empréstimos.
    """
    livros = carregar_livros()
    id_livro = input("ID do livro: ")
    id_usuario = input("ID do usuário: ")

    usuarios = carregar_usuarios()

    houve_mudanca = False
    for livro in livros:
        if livro[0] == id_livro:
            if livro[3] == "0":
                livro[3] = "1"
                houve_mudanca = True
                for usuario in usuarios:
                    if usuario[0] == id_usuario:
                        usuario[2] = "0"
                print("Devolução registrada com sucesso.")
            else:
                print("Este livro já consta como disponível.")
            break

    if houve_mudanca:
        salvar_livros(livros)
        salvar_usuarios(usuarios)


def main():
    inicializar_dados()
    while True:
        print("\n=== SISTEMA DE BIBLIOTECA v1.0.4 ===")
        print("1 - Listar livros")
        print("2 - Emprestar livro")
        print("3 - Devolver livro")
        print("4 - Sair")
        opcao = input("Opção: ")

        if opcao == "1":
            listar_livros()
        elif opcao == "2":
            emprestar_livro()
        elif opcao == "3":
            devolver_livro()
        elif opcao == "4":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()