'''3) Escreva um programa que encontre o valor máximo entre 2 números
Exemplo:
Entrada:

Digite um número: 2
Digite outro número: 1

Saída:

O número 2 é maior que o número 1'''

num1 = int(input('Digite um número: '))
num2 = int(input('Digite outro número: '))

if num1>num2:
    print(f'O número {num1} é maior que o {num2}')

elif num2>num1:
    print(f'O número {num2} é maior que o {num1}')

else:
    print('Os números são iguais')

