
# ============================================================
# AULA 4 ex.3 - PYTHON
# Assunto: Operador de pertencimento (in)
# ============================================================


# Cria uma variável do tipo string
nome = "Maria"

# Cria uma lista contendo nomes de frutas
frutas = ["maçã", "laranja", "manga"]


# ------------------------------------------------------------
# 1. VERIFICANDO SE UMA LETRA EXISTE EM UMA STRING
# ------------------------------------------------------------

# Verifica se a letra "a" está presente no nome
if "a" in nome:
    print("A letra 'a' está no seu nome")
else:
    print("Letra 'a' inexistente")


# ------------------------------------------------------------
# 2. VERIFICANDO SE UM ELEMENTO EXISTE EM UMA LISTA
# ------------------------------------------------------------

# Verifica se "maçã" está presente na lista de frutas
if "maçã" in frutas:
    print("A fruta está na lista")
else:
    print("A fruta não está na lista")


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# A letra 'a' está no seu nome
# A fruta está na lista


# ============================================================
# SINTAXES NOVAS PARA CONSULTA
# ============================================================

# A) OPERADOR IN
#
# Verifica se um elemento existe em uma sequência.
#
# Sintaxe:
# elemento in sequencia
#
# Exemplo:
# "a" in "Maria"
# "maçã" in frutas


# B) OPERADOR NOT IN
#
# Verifica se um elemento NÃO existe em uma sequência.
#
# Sintaxe:
# elemento not in sequencia
#
# Exemplo:
# "uva" not in frutas


# ============================================================
# FIM DA AULA 4
# ============================================================
