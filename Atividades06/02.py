'''
2)Crie um programa em Python utilizando um dicionário abaixo para armazenar os livros, seus autores e os anos de publicação.
'''
biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}
'''
O programa deverá:

Exibir todos os livros cadastrados e suas informações.
Permitir pesquisar um livro pelo título.
Permitir cadastrar um novo livro.
Permitir alterar o autor de um livro cadastrado.
Permitir excluir um livro do dicionário.
Exibir a quantidade total de livros cadastrados.
'''

while True:
    print("\nBiblioteca Virtual\n")
    print("1 - Exibir todos os livros")
    print("2 - Pesquisar livro pelo título")
    print("3 - Cadastrar novo livro")
    print("4 - Alterar o autor de um livro")
    print("5 - Excluir um livro")
    print("6 - Exibir quantidade total de livros")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        if not biblioteca:
            print("Nenhum livro cadastrado.")
        else:
            for titulo, dados in biblioteca.items():
                print(f"Título: {titulo}")
                print(f"Autor: {dados['autor']}")
                print(f"Ano: {dados['ano']}")
                print(f"Status: {dados['status']}")
                print("--------------------")

    elif opcao == "2":
        titulo = input("Digite o título do livro: ")
        if titulo in biblioteca:
            dados = biblioteca[titulo]
            print(f"Título: {titulo}")
            print(f"Autor: {dados['autor']}")
            print(f"Ano: {dados['ano']}")
            print(f"Status: {dados['status']}")
        else:
            print("Livro não encontrado.")

    elif opcao == "3":
        titulo = input("Digite o título do novo livro: ")
        if titulo in biblioteca:
            print("Já existe um livro com esse título.")
        else:
            autor = input("Digite o autor: ")
            ano = int(input("Digite o ano de publicação: "))
            status = input("Digite o status (Disponível/Emprestado): ")
            biblioteca[titulo] = {
                "autor": autor,
                "ano": ano,
                "status": status
            }
            print("Livro cadastrado com sucesso!")

    elif opcao == "4":
        titulo = input("Digite o título do livro: ")
        if titulo in biblioteca:
            novo_autor = input("Digite o novo autor: ")
            biblioteca[titulo]["autor"] = novo_autor
            print("Autor alterado com sucesso!")
        else:
            print("Livro não encontrado.")

    elif opcao == "5":
        titulo = input("Digite o título do livro que deseja excluir: ")
        if titulo in biblioteca:
            del biblioteca[titulo]
            print("Livro excluído com sucesso!")
        else:
            print("Livro não encontrado.")

    elif opcao == "6":
        print(f"Quantidade total de livros: {len(biblioteca)}")

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")