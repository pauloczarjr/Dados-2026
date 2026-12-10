
# ============================================================
# AULA 11 ex6 - PYTHON
# Assunto: Conjuntos (set) aplicados ao controle de estoque
# ============================================================


# Produtos atualmente disponíveis no estoque
estoque = {"Notebook", "Mouse", "Teclado", "Monitor"}

# Produtos solicitados pelo cliente
pedido = {"Mouse", "Monitor", "Impressora"}


# ------------------------------------------------------------
# 1. PRODUTOS DISPONÍVEIS
# ------------------------------------------------------------

# Identifica os produtos que estão no estoque
# e também aparecem no pedido.
print(estoque.intersection(pedido))


# ------------------------------------------------------------
# 2. PRODUTOS INDISPONÍVEIS
# ------------------------------------------------------------

# Identifica os produtos solicitados
# que não existem no estoque.
print(pedido.difference(estoque))


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# {'Mouse', 'Monitor'}
# {'Impressora'}


# OBSERVAÇÃO:
# A ordem dos elementos exibidos pode variar,
# pois conjuntos (set) não possuem ordem fixa.


# ============================================================
# FIM DA AULA 11 ex6
# ============================================================
