'''2)Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
O programa deverá:
Solicitar o nome dos produtos.
Armazenar os nomes em uma lista chamada produtos.
Solicitar a quantidade em estoque de cada produto.
Armazenar as quantidades em uma lista chamada quantidades.

Utilizar try e except para tratar entradas inválidas.
Utilizar raise para gerar erros personalizados quando:
    A quantidade informada for negativa.
    A quantidade informada for maior que 1000.
    O nome do produto estiver vazio.

Exibir todos os produtos e suas respectivas quantidades.
Calcular e exibir o total de produtos em estoque.
Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto'''


'''produtos = []
quantidades = []

while True:

    try:
        nome = input("Digite o nome do produto: ")

        if nome.strip() == "":
            raise ValueError("O nome do produto não pode ficar vazio!")

        try:
            quantidade = int(input("Digite a quantidade em estoque: "))
        except ValueError:
            raise ValueError("Digite uma quantidade válida usando apenas números inteiros!")

        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa!")

        if quantidade > 1000:
            raise ValueError("A quantidade não pode ser maior que 1000!")

        produtos.append(nome)
        quantidades.append(quantidade)

        print("Produto cadastrado com sucesso!")

    except ValueError as erro:
        print(f"Erro: {erro}")

    # Validando a resposta S ou N
    while True:
        continuar = input("\nDeseja cadastrar outro produto? (S/N): ").strip().upper()

        if continuar == "S" or continuar == "N":
            break
        else:
            print("Opção inválida! Digite apenas S ou N.")

    if continuar == "N":
        break

# Exibindo os produtos
print("\n--- PRODUTOS CADASTRADOS ---")

for i in range(len(produtos)):
    print(f"Produto: {produtos[i]} | Quantidade: {quantidades[i]}")

# Calculando o total
total = sum(quantidades)

print(f"\nTotal de produtos em estoque: {total}")'''

produto = []
quantidade = []

while True:
    try:
        nome_produto = input("\nDigite o nome do produto: ").title()
        if len(nome_produto.strip()) == 0:
            raise ValueError("Nome inserido sem caracteres!")
        else:
            produto.append(nome_produto)

        qtd_produto = int(input("Digite a quantidade do produto: "))
        if qtd_produto < 0 or qtd_produto > 1000:
            raise ValueError(
                f"Quantidade {qtd_produto}, não pode ser menor que 0 ou maior de 1000!"
            )
        elif not isinstance(qtd_produto, int) or isinstance(qtd_produto, bool):
            raise ValueError(f"{quantidade} não é um valor inteiro!")
        else:
            quantidade.append(qtd_produto)

        sair = False
        while True:
            opcao = input("\nDeseja cadastrar mais produtos? (S / N): ").upper()
            if opcao == "N":
                sair = True
                break
            elif opcao == "S":
                break
            else:
                print("Opção inválida!")
        if sair == True:
            break
    except ValueError as error:
        print(error)

for i in range(len(produto)):
    print(f"\n| {produto[i]} : qts -> {quantidade[i]} |")
print(f"\nTotal de produtos: {sum(quantidade)}")