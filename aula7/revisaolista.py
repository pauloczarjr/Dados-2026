paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolívia"]

pais = input("Insira o país que será removido da lista: ")

for i in paises:
    if pais.upper() == i.upper():
        paises.remove(i)
        print("País removido com sucesso!")
        break
else:
    print("País não encontrado.")

print(paises)
