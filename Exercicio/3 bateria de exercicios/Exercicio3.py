'''3)Ler uma lista de 10 números e mostre-os na ordem invertida.'''

'''numeros = []

for i in range(10):
    numero = int(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

numeros.reverse()

print("Números na ordem invertida:")
print(numeros)'''

lista = []
while len(lista) < 10:
    numero=int(input("Insira 10 números: "))
    lista.append(numero)
print(lista[::-1])