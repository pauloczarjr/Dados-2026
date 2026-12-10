# ENTRADA DE DADOS

# Recebe as duas notas do aluno.
# float() converte os valores digitados para números decimais.

nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))


# CÁLCULO DA MÉDIA

# Soma as duas notas e divide o resultado por 2.

media = (nota1 + nota2) / 2


# EXIBIÇÃO DA MÉDIA

# :.1f apresenta a média com apenas uma casa decimal.

print(f'Média: {media:.1f}')


# CLASSIFICAÇÃO DO ALUNO

# Verifica se a média é maior ou igual a 9.
if media >= 9:
    print('Aprovado com méritos!')

# Caso a primeira condição seja falsa,
# verifica se a média é maior ou igual a 7.
elif media >= 7:
    print('Aprovado')

# Caso as condições anteriores sejam falsas,
# verifica se a média é maior ou igual a 5.
elif media >= 5:
    print('Recuperação')

# Se nenhuma das condições anteriores for verdadeira,
# executa o bloco ELSE.
else:
    print('Reprovado')


# FINALIZAÇÃO DO PROGRAMA

# Está fora da estrutura condicional.
# Portanto, será executado independentemente do resultado.

print('Fim do Programa')