# ENTRADA DE DADOS

# Recebe um número digitado pelo usuário.
# int() converte o valor para número inteiro.

numero = int(input('Digite um número: '))


# VERIFICAÇÃO DE NÚMERO PAR OU ÍMPAR

# O operador % retorna o resto da divisão.
# Se o resto da divisão por 2 for igual a zero,
# significa que o número é par.

if numero % 2 == 0:
    print('Número par')

# Caso contrário, o número é ímpar.

else:
    print('Número ímpar')