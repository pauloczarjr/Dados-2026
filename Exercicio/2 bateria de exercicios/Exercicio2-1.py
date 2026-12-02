'''1)Pedir o usuário para digitar um número e mostrar a tabuada desse número'''

num = int(input('Digite um número: '))

for i in range(1, 11):
    print(f'{num} x {i} = {num * i}')