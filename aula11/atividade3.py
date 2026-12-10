
# ============================================================
# AULA 11 ex3 - PYTHON
# Assunto: Função zip() - Combinação de listas
# ============================================================


# Cria uma lista com nomes
nomes = ["Carlos", "Adriano", "Maria"]

# Cria uma lista com idades
idades = [11, 21, 45]


# ------------------------------------------------------------
# 1. ZIP CONVERTIDO PARA DICIONÁRIO
# ------------------------------------------------------------

# Combina nomes e idades em pares.
# dict() transforma os pares em um dicionário.
dicionario = dict(zip(nomes, idades))

# Exibe o dicionário
print(dicionario)


# ------------------------------------------------------------
# 2. ZIP CONVERTIDO PARA TUPLA
# ------------------------------------------------------------

# Combina os elementos e armazena os pares em uma tupla
tupla = tuple(zip(nomes, idades))

# Exibe a tupla
print(tupla)


# ------------------------------------------------------------
# 3. ZIP CONVERTIDO PARA LISTA
# ------------------------------------------------------------

# Combina os elementos e armazena os pares em uma lista
lista = list(zip(nomes, idades))

# Exibe a lista
print(lista)


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# {'Carlos': 11, 'Adriano': 21, 'Maria': 45}
#
# (('Carlos', 11), ('Adriano', 21), ('Maria', 45))
#
# [('Carlos', 11), ('Adriano', 21), ('Maria', 45)]


# ============================================================
# SINTAXES NOVAS PARA CONSULTA
# ============================================================

# A) FUNÇÃO ZIP()
#
# Sintaxe:
# zip(lista1, lista2)
#
# Combina os elementos correspondentes das listas.


# B) ZIP CONVERTIDO PARA DICIONÁRIO
#
# dict(zip(lista1, lista2))


# C) ZIP CONVERTIDO PARA TUPLA
#
# tuple(zip(lista1, lista2))


# D) ZIP CONVERTIDO PARA LISTA
#
# list(zip(lista1, lista2))


# ============================================================
# FIM DA AULA 11 ex3
# ============================================================
