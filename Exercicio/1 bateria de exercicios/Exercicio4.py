'''4) Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
Exemplo:
Entrada: 10 * 2
Saída esperada: 10 * 2 = 20'''

num1 = float(input('Digite um número: '))
operador = input('Digite um dos operadores : soma (+), subtração(-), multiplicação(*) e divisão(/): ')
num2 = float(input('Digite outro número: '))

if operador == "+":
    print(f'Resultado : {num1+num2:.2f}')
elif operador == "-":
    print(f'Resultado : {num1-num2:.2f}')
elif operador == "*":
    print(f'Resultado : {num1*num2:.2f}')
elif operador == "/":
    if num2 == 0:
        print('Não é possível dividir por zero.')
    else:
        print(f'Resultado : {num1/num2:.2f}')
else:
    print('Operador indisponivel')