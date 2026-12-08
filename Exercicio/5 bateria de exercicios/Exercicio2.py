'''
2)Crie um programa em Python utilizando um dicionário abaixo
 para armazenar os livros, seus autores e os anos de publicação.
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
O programa deverá:
Exibir todos os livros cadastrados e suas informações.
Permitir pesquisar um livro pelo título.
Permitir cadastrar um novo livro.
Permitir alterar o autor de um livro cadastrado.
Permitir excluir um livro do dicionário.
Exibir a quantidade total de livros cadastrados.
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


Menu = """
0 - Fechar o Sistema
1 - Exibir Todos os Livros
2 - Pesquisar um Livro
3 - Cadastrar um Livro
4 - Alterar o Nome de um Autor 
5 - Excluir um Livro
6 - Exibir a Quantidade de Livros Cadastrados
"""

while True:
    print(Menu)
    opcao =int(input("Digite a opção desejada: "))

    match opcao:
        case 0:
            print("Sistema Encerrado com Sucesso!")
            break
        case 1:
            for nome, livro in biblioteca.items():
                print(f"Título: {nome}") 
                print(f"Informações: {livro}")
                print()
        case 2:
            busca_titulo = input("Digite o Título do Livro pesquisado: ")
            if busca_titulo in biblioteca:
                print(biblioteca[busca_titulo])
            else:
                print("Livro não encontrado!")
        case 3:
            print("CADASTRO LIVROS")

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

            print(biblioteca)
        case 4:
            busca_titulo = input("Digite o Título do Livro a alterar o autor: ")
            biblioteca[busca_titulo]["autor"] = novo_autor = input("Digite o novo autor: ")

            print(biblioteca)
        case 5:
            exc_livro = input("Digite o Título do livro que se quer excluído: ")
            if exc_livro in biblioteca:
                del biblioteca[exc_livro]
            else:
                print(f"O Livro {exc_livro} não faz parte da biblioteca!")
            print(biblioteca)
        case 6:
            print(f"Existem {len(biblioteca)} livros cadastrados na biblioteca!")
        case _:
            print("Digite uma opção válida!")


