'''Faça um programa para imprimir:
1
1 2
1 2 3
1 2 3 4
...
1 2 3 4 5 ... n-2 n-1 n
Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.'''

def contador (n):
    for i in range(n + 1):
        for j in range(i):
            print(j+1, end=" ")
        print()



n = int(input("Digite um número inteiro: "))


contador(n)

