
# ============================================================
# AULA 4 - PYTHON
# Assunto: Simulação de saque bancário
# ============================================================


# Solicita o nome do cliente
nome = input("Nome do cliente: ")

# Solicita o saldo atual e converte o texto para número decimal
saldo = float(input("Digite o saldo do cliente: "))

# Solicita o valor que o cliente deseja sacar
saque = float(input("Digite o valor do saque: "))


# ------------------------------------------------------------
# 1. VALIDAÇÃO DO SAQUE
# ------------------------------------------------------------

# Verifica se o valor solicitado é zero ou negativo
if saque <= 0:
    print("Valor do saque inválido!")

# Verifica se o saque é maior que o saldo disponível
elif saque > saldo:
    print("Valor insuficiente para realizar o saque!")

else:

    # Subtrai o valor do saque do saldo atual
    # Equivale a: saldo = saldo - saque
    saldo -= saque

    # Exibe a confirmação e o saldo atualizado
    # \n quebra a linha dentro da mensagem
    # :.2f apresenta o saldo com duas casas decimais
    print(f"Saque realizado com sucesso.\n"
          f"{nome}, seu saldo atual é R$ {saldo:.2f}")


# ============================================================
# 2. SINTAXES NOVAS PARA CONSULTA
# ============================================================

# A) OPERADOR DE ATRIBUIÇÃO COM SUBTRAÇÃO
#
# Sintaxe:
# variavel -= valor
#
# Equivale a:
# variavel = variavel - valor


# B) QUEBRA DE LINHA
#
# Sintaxe:
# \n
#
# Exemplo:
# print("Primeira linha\nSegunda linha")


# ============================================================
# FIM DA AULA 4
# ============================================================
