
# ============================================================
# EXEMPLO 6 - FUNÇÕES EM PYTHON
# Assunto: Dicionários, listas, for e cálculo de comissões
# ============================================================


# Calcula as comissões de um vendedor
def calcular_comissao(lista):

    # Comissão de R$ 20,00 por venda realizada
    comissao_quant_venda = 20 * len(lista)

    # Comissão de 1% sobre o total das vendas
    comissao_percentual = (1 / 100) * sum(lista)

    # Retorna os dois resultados em uma tupla
    return comissao_quant_venda, comissao_percentual


# Dicionário contendo os vendedores e suas respectivas vendas
vendas = {
    "Carlos": [200, 600, 1000, 2000, 5000, 3000],
    "Ana": [800, 100, 1000, 2000, 5000, 3000],
    "Adriana": [100, 400, 1000, 2000, 5000, 3000],
    "Alberto": [250, 500, 1000, 2000, 5000, 3000]
}


# Percorre cada vendedor (chave) do dicionário
for vendedor in vendas:

    # Acessa a lista de vendas do vendedor atual
    # e recebe os dois resultados da função
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])

    # Exibe o nome do vendedor
    print(f"Vendedor: {vendedor}")

    # Exibe a comissão por quantidade de vendas
    print(f"Comissão por quantidade: {comissao1:.2f}")

    # Exibe a comissão percentual
    print(f"Comissão por percentual: {comissao2:.2f}")


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# Vendedor: Carlos
# Comissão por quantidade: 120.00
# Comissão por percentual: 118.00
#
# Vendedor: Ana
# Comissão por quantidade: 120.00
# Comissão por percentual: 119.00
#
# Vendedor: Adriana
# Comissão por quantidade: 120.00
# Comissão por percentual: 115.00
#
# Vendedor: Alberto
# Comissão por quantidade: 120.00
# Comissão por percentual: 117.50


# ============================================================
# FIM DA EXEMPLO 6
# ============================================================
