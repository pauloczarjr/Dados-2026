'''2)Leia a idade de uma determinada quantidade de pessoas que também 
deverá ser informada pelo usuário e diga no final quantos são de maior
e menor idade.'''

quantidade_pessoas = int(input("Quantas pessoas você quer analisar? "))
maior = 0
menor = 0

for i in range(1,quantidade_pessoas+1):
    idade = int(input(f"Digite a idade da pessoa {i}: "))
    if idade >= 18:
        maior += 1
    else:
        menor += 1

print(f"\nNúmero de pessoas maiores de idade: {maior}\nNúmero de pessoas menores de idade: {menor}")
