nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite um nome a ser procurado: ")

for nome in nomes:
    if procurar.upper() == nome.upper():
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado!")

