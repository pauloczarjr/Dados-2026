"""paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome do pais: ")

for i in paises: 
    if pais.lower() == i.lower():
        print ("Pais encontrado")
        break
else: 
    print("Pais não encontrado")"""



"""lista = [10,40,20,30]
soma = 0
for i in lista:
    soma = soma+i
print(f"soma da lista {soma}")"""


lista = [10,40,20,30]
maior = 0
menor = 999
for i in lista:
    if i > maior:
        maior = i
    if i < menor:
        menor = i
print(f"maior {maior}")
print(f"menor {menor}")

