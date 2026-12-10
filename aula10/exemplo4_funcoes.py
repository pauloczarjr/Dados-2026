
# ============================================================
# EXEMPLO 04 - FUNÇÕES EM PYTHON
# Assunto: Funções com mais de um retorno
# ============================================================


# ------------------------------------------------------------
# 1. RETORNANDO MÚLTIPLOS VALORES (TUPLA)
# ------------------------------------------------------------

# Recebe dois números e retorna quatro operações matemáticas
def operacoes(a, b):

    # Retorna os resultados separados por vírgula.
    # O Python agrupa esses valores em uma tupla.
    return a + b, a - b, a * b, a / b


# Recebe os quatro valores retornados pela função.
# Cada resultado é armazenado em uma variável diferente.
soma, sub, mult, div = operacoes(10, 2)

# Exibe os resultados
print(f"Soma: {soma}")
print(f"Subtração: {sub}")
print(f"Multiplicação: {mult}")
print(f"Divisão: {div}")


# ------------------------------------------------------------
# 2. RETORNANDO UMA LISTA
# ------------------------------------------------------------

# Recebe dois números e retorna os resultados em uma lista
def opera(a, b):

    # Os colchetes [] criam uma lista com os quatro resultados
    return [a + b, a - b, a * b, a / b]


# Armazena a lista completa retornada pela função
resultados = opera(10, 2)

# Acessa o quarto elemento da lista utilizando o índice 3
print(f"Divisão: {resultados[3]}")


# ============================================================
# 3. SINTAXES NOVAS PARA CONSULTA
# ============================================================

# A) RETORNAR MÚLTIPLOS VALORES (TUPLA)
#
# Sintaxe:
#
# def nome_funcao():
#     return valor1, valor2, valor3
#
# Recebendo os valores:
#
# variavel1, variavel2, variavel3 = nome_funcao()


# B) RETORNAR UMA LISTA
#
# Sintaxe:
#
# def nome_funcao():
#     return [valor1, valor2, valor3]
#
# Recebendo a lista:
#
# resultados = nome_funcao()


# C) ACESSAR UM ELEMENTO DA LISTA
#
# Sintaxe:
#
# nome_da_lista[indice]
#
# Exemplo:
#
# resultados[0] -> primeiro elemento
# resultados[1] -> segundo elemento
# resultados[2] -> terceiro elemento
# resultados[3] -> quarto elemento


# ============================================================
# 4. RESULTADO ESPERADO NO TERMINAL
# ============================================================

# Soma: 12
# Subtração: 8
# Multiplicação: 20
# Divisão: 5.0
# Divisão: 5.0


# ============================================================
# FIM DA EXEMPLO 04
# ============================================================
