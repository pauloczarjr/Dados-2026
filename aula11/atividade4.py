
# ============================================================
# AULA 11 ex4- PYTHON
# Assunto: Conjuntos (set) e operações
# ============================================================


# Cria dois conjuntos com números inteiros
a = {1, 2, 3, 4, 4, 4, 4}
b = {3, 4, 5, 6}


# ------------------------------------------------------------
# 1. UNIÃO DE CONJUNTOS
# ------------------------------------------------------------

# Combina todos os elementos dos dois conjuntos,
# eliminando os valores duplicados.
# Operador alternativo: a | b
print(a.union(b))


# ------------------------------------------------------------
# 2. DIFERENÇA ENTRE CONJUNTOS
# ------------------------------------------------------------

# Retorna os elementos que existem em b,
# mas não existem em a.
# Operador alternativo: b - a
print(b.difference(a))


# ------------------------------------------------------------
# 3. INTERSEÇÃO DE CONJUNTOS
# ------------------------------------------------------------

# Retorna apenas os elementos que existem
# nos dois conjuntos simultaneamente.
# Operador alternativo: a & b
print(a.intersection(b))


# ------------------------------------------------------------
# 4. DIFERENÇA SIMÉTRICA
# ------------------------------------------------------------

# Retorna os elementos que existem em apenas um
# dos conjuntos, excluindo os elementos em comum.
# Operador alternativo: a ^ b
print(a.symmetric_difference(b))


# ------------------------------------------------------------
# 5. TESTES LÓGICOS - SUBCONJUNTOS
# ------------------------------------------------------------

# Verifica se todos os elementos de a estão contidos em b
print(a <= b)

# Outra maneira de verificar se a é subconjunto de b
print(a.issubset(b))


# ------------------------------------------------------------
# 6. TESTES LÓGICOS - SUPERCONJUNTOS
# ------------------------------------------------------------

# Verifica se a contém todos os elementos de b
print(a >= b)

# Outra maneira de verificar se a é superconjunto de b
print(a.issuperset(b))


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# {1, 2, 3, 4, 5, 6}
# {5, 6}
# {3, 4}
# {1, 2, 5, 6}
# False
# False
# False
# False


# ============================================================
# SINTAXES PARA CONSULTA
# ============================================================

# CRIAR UM CONJUNTO:
# conjunto = {1, 2, 3, 4}

# UNIÃO:
# a.union(b)
# a | b

# DIFERENÇA:
# a.difference(b)
# a - b

# INTERSEÇÃO:
# a.intersection(b)
# a & b

# DIFERENÇA SIMÉTRICA:
# a.symmetric_difference(b)
# a ^ b

# SUBCONJUNTO:
# a.issubset(b)
# a <= b

# SUPERCONJUNTO:
# a.issuperset(b)
# a >= b


# ============================================================
# FIM DA AULA 11 ex4
# ============================================================
