
# ============================================================
# AULA 11 - PYTHON
# Assunto: Desempacotamento (Unpacking)
# ============================================================


# Cria três listas com informações de pessoas
pessoa = ["Jorge", 18, "Programador", "Java"]
pessoa1 = ["Marcos", 28, "Programador", "Python"]
pessoa2 = ["Ana", 35, "Programador", "C++"]


# ------------------------------------------------------------
# 1. DESEMPACOTAMENTO COM * NO FINAL
# ------------------------------------------------------------

# A variável a recebe o primeiro elemento.
# A variável b recebe todos os elementos restantes em uma lista.
a, *b = pessoa

print(a)
print(b)


# ------------------------------------------------------------
# 2. DESEMPACOTAMENTO COM * NO INÍCIO
# ------------------------------------------------------------

# A variável c recebe todos os elementos, exceto o último.
# A variável d recebe o último elemento.
*c, d = pessoa1

print(c)
print(d)


# ------------------------------------------------------------
# 3. DESEMPACOTAMENTO COM * NO MEIO
# ------------------------------------------------------------

# A variável e recebe o primeiro elemento.
# A variável f recebe o segundo elemento.
# A variável g recebe todos os elementos restantes em uma lista.
e, f, *g = pessoa2

print(e)
print(f)
print(g)


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# Jorge
# [18, 'Programador', 'Java']
#
# ['Marcos', 28, 'Programador']
# Python
#
# Ana
# 35
# ['Programador', 'C++']


# ============================================================
# SINTAXES DO DESEMPACOTAMENTO
# ============================================================

# A) ASTERISCO NO FINAL:
# primeiro, *restante = lista
#
# B) ASTERISCO NO INÍCIO:
# *restante, ultimo = lista
#
# C) ASTERISCO NO MEIO:
# primeiro, segundo, *restante = lista


# ============================================================
# FIM DA AULA 11
# ============================================================
