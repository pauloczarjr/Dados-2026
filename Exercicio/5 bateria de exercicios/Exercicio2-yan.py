# 2)Crie um programa em Python utilizando um dicionário abaixo para armazenar os livros, seus autores e os anos de publicação.
#
biblioteca = {
    "Use a Cabeça Java": {"autor": "Kathy Sierra", "ano": 2002, "status": "Disponível"},
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível",
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível",
    },
    "1984": {"autor": "George Orwell", "ano": 1949, "status": "Disponível"},
    "Extraordinário": {"autor": "R. J. Palacio", "ano": 2012, "status": "Disponível"},
}
#
# O programa deverá:
#
# Exibir todos os livros cadastrados e suas informações.
# Permitir pesquisar um livro pelo título.
# Permitir cadastrar um novo livro.
# Permitir alterar o autor de um livro cadastrado.
# Permitir excluir um livro do dicionário.
# Exibir a quantidade total de livros cadastrados.

while True:
    opcao = 0

    print("\nOpções:")
    print("Opção 1 - Listar todos os livros")
    print("Opção 2 - Pesquisar um livro")
    print("Opção 3 - Cadastrar um novo livro")
    print("Opção 4 - Alterar o autor de um livro")
    print("Opção 5 - Excluir um livro cadastrado")
    print("Opção 6 - Exibir total de livros cadastrados")
    print("Opção 0 - Salvar e fechar o programa")
    opcao = input("Digite sua escolha: ")

    match opcao:
        case "1":
            print("\nLista de livros:\n")
            for livro, info in biblioteca.items():
                print(f"Título: {livro}")
                print(f"Autor: {info['autor']}")
                print(f"Ano: {info['ano']}")
                print(f"Status: {info['status']}")
                print("------------------------------")

        case "2":
            titulo = input("\nDigite o nome do livro pretendido: ").title()
            if titulo in biblioteca:
                print(f"Título: {titulo.title()}")
                print(f"Autor: {biblioteca[titulo]['autor']}")
                print(f"Ano: {biblioteca[titulo]['ano']}")
                print(f"Status: {biblioteca[titulo]['status']}")
            else:
                print("\nEsse livro ainda não está disponível na nossa biblioteca!")
        case "3":
            titulo = input("\nDigite o nome do Livro: ").title()
            autor = input("Digite o nome do Autor: ").title()
            ano = int(input("Digite o Ano do Livro: "))
            status = "Disponível"
            if not titulo in biblioteca:
                biblioteca[titulo] = {"autor": autor, "ano": ano, "status": status}
            else:
                print(
                    f"\nO lívro {titulo} já existe na nossa Biblioteca! Tente cadastrar outro."
                )
        case "4":
            titulo = input("\nDigite o título do livro que deseja alterar o Autor: ")
            if not titulo in biblioteca:
                print(
                    f"O livro {titulo} não foi encontrado em nossa biblioteca! Tente outro título."
                )
            else:
                autor = input(f"Digite o novo nome de Autor para o livro {titulo}: ")
                biblioteca[titulo].update({"autor": autor})
        case "5":
            titulo = input("\nDigite o título do livro que deseja excluir: ")
            if not titulo in biblioteca:
                print(
                    f"O livro {titulo} não foi encontrado em nossa biblioteca! Tente outro título."
                )
            else:
                biblioteca.pop(titulo)
        case "6":
            print(f"\nO total de livros cadastrados é {len(biblioteca)}!")
        case "0":
            break
        case _:
            print(
                "\nO valor digitado não faz parte das opções disponíveis! Tente novamente."
            )
print("Programa salvo e finalizado!")