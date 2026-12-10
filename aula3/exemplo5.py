# OPERADOR TERNÁRIO

# Recebe a idade do usuário.
idade = int(input("Digite sua idade: "))

# Verifica a condição e atribui um texto à variável resposta.
# Se idade >= 18, recebe "Maior de idade".
# Caso contrário, recebe "Menor de Idade".

resposta = "Maior de idade" if idade >= 18 else "Menor de Idade"

print(resposta)


# OPERADOR TERNÁRIO COMPARANDO DOIS NÚMEROS

a = 10
b = 5

# Se a for maior que b, maior recebe o valor de a.
# Caso contrário, recebe o valor de b.

maior = a if a > b else b

print(f'Maior número: {maior}')


# OPERADOR TERNÁRIO ANINHADO

nota = 8

# Verifica as condições em sequência:
# Nota >= 9: Aprovado com louvor!
# Nota >= 7: Aprovado
# Caso contrário: Reprovado

situação = 'Aprovado com louvor!' if nota >= 9 else 'Aprovado' if nota >= 7 else 'Reprovado'

print(situação)


# CONDIÇÃO COM VALOR BOOLEANO TRUE

# Como a condição é True, o bloco será sempre executado.

if True:
    print('Imprima algo')
    print('teste')


# TESTE COM VALORES BOOLEANOS

ativo = True

# O operador not inverte o valor booleano.
# Como ativo é True, not ativo será False.
# Portanto, o bloco IF não será executado e o ELSE será executado.

if not ativo:
    print('inativado')
else:
    print('O recurso está ok')