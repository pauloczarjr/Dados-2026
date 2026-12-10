
# ============================================================
# EXEMPLO 5 - FUNÇÕES EM PYTHON
# Assunto: Funções, listas, len(), sum() e múltiplos retornos
# ============================================================


# Define uma função que recebe uma lista de vendas
def calcular_comissao(lista):

    # Calcula R$ 20,00 de comissão para cada venda realizada
    # len(lista) conta quantos elementos existem na lista
    comissao_quant_venda = 20 * len(lista)

    # Calcula 1% sobre a soma de todas as vendas
    # sum(lista) soma todos os valores da lista
    comissao_percentual = (1 / 100) * sum(lista)

    # Retorna os dois resultados em uma tupla
    return comissao_quant_venda, comissao_percentual


# Cria uma lista contendo os valores das vendas
vendas = [200, 500, 1000, 2000, 5000, 3000]


# Chama a função e exibe os dois valores retornados
# Como existem dois valores separados por vírgula no return,
# o resultado é uma tupla
print(calcular_comissao(vendas))


# Chama e exibe novamente a função
# Repetição mantida conforme o exemplo do professor
print(calcular_comissao(vendas))


# Recebe os dois valores retornados pela função
# e distribui cada um em sua respectiva variável
comissao_vendas, comissao_percentual = calcular_comissao(vendas)


# Exibe as comissões separadamente utilizando f-string
print(f"Comissão por quantidade de vendas: {comissao_vendas}")
print(f"Comissão por percentual: {comissao_percentual}")


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# (120, 117.0)
# (120, 117.0)
# Comissão por quantidade de vendas: 120
# Comissão por percentual: 117.0


# ============================================================
# NOVAS SINTAXES PARA CONSULTA
# ============================================================

# LEN() - Conta a quantidade de elementos
#
# Sintaxe:
# len(lista)
#
# Exemplo:
# len([10, 20, 30])
# Resultado: 3


# SUM() - Soma os valores de uma lista
#
# Sintaxe:
# sum(lista)
#
# Exemplo:
# sum([10, 20, 30])
# Resultado: 60


# ============================================================
# FIM DA EXEMPLO 5
# ============================================================
