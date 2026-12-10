# ENTRADA DE DADOS

# Recebe a idade digitada pelo usuário.
# int() converte o valor para número inteiro.

idade = int(input('Digite a idade: '))


# CLASSIFICAÇÃO DA IDADE

# Se a idade for menor que 12, classifica como criança.

if idade < 12:
    print('Você é criança')


# Se a primeira condição for falsa,
# verifica se a idade é maior ou igual a 12
# E menor que 18.

elif idade >= 12 and idade < 18:
    print('Você é adolescente')


# Se nenhuma das condições anteriores for verdadeira,
# classifica como adulto.

else:
    print('Você é adulto.')