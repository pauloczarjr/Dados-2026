
# ============================================================
# AULA 4 ex2 - PYTHON
# Assunto: Operadores lógicos e operador ternário
# ============================================================


# Define a idade da pessoa
idade = 20

# Informa se a pessoa possui habilitação
# True representa verdadeiro
possui_habilitacao = True


# ------------------------------------------------------------
# 1. CONDICIONAL TRADICIONAL (IF / ELSE)
# ------------------------------------------------------------

# Verifica se a pessoa tem 18 anos ou mais
# E se possui habilitação.
# As duas condições precisam ser verdadeiras.
if idade >= 18 and possui_habilitacao:

    print("Pode dirigir")

else:

    print("Não pode dirigir")


# ------------------------------------------------------------
# 2. OPERADOR TERNÁRIO
# ------------------------------------------------------------

# Executa a mesma verificação em uma única linha.
# Se a condição for verdadeira, retorna "Pode dirigir".
# Caso contrário, retorna "Não pode dirigir."
print("Pode dirigir" if idade >= 18 and possui_habilitacao
      else "Não pode dirigir.")


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# Pode dirigir
# Pode dirigir


# ============================================================
# 3. SINTAXE NOVA PARA CONSULTA
# ============================================================

# OPERADOR TERNÁRIO:
#
# Sintaxe:
#
# valor_se_verdadeiro if condição else valor_se_falso
#
# Exemplo:
#
# resultado = "Aprovado" if nota >= 7 else "Reprovado"


# ============================================================
# FIM DA AULA 4 ex2
# ============================================================
