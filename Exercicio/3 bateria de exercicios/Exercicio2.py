'''2) Escreva um programa que remova todos os elementos ímpares de uma lista'''

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in lista:
    if i % 2 != 0:
        lista.remove(i)

print(lista)