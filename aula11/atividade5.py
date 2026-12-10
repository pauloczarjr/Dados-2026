
# ============================================================
# AULA 11 ex5 - PYTHON
# Assunto: Aplicação de conjuntos (set)
# ============================================================


# Cria um conjunto com as pessoas que João segue
joao = {"Maria", "Pedro", "Lucas", "Julia"}

# Cria um conjunto com as pessoas que Marina segue
marina = {"Pedro", "Julia", "Amanda", "Carlos"}


# ------------------------------------------------------------
# 1. PESSOAS QUE AMBOS SEGUEM (INTERSEÇÃO)
# ------------------------------------------------------------

# Retorna os nomes que aparecem nos dois conjuntos
print(joao.intersection(marina))

# Outra forma de realizar a mesma operação
print(joao & marina)


# ------------------------------------------------------------
# 2. PESSOAS QUE SOMENTE MARINA SEGUE (DIFERENÇA)
# ------------------------------------------------------------

# Retorna as pessoas que Marina segue,
# mas que não aparecem no conjunto de João
print(marina - joao)


# ------------------------------------------------------------
# 3. TOTAL DE PESSOAS DIFERENTES SEGUIDAS PELOS DOIS
# ------------------------------------------------------------

# Une os dois conjuntos, eliminando nomes repetidos.
# len() conta quantos elementos existem no resultado.
print(len(joao | marina))


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# {'Pedro', 'Julia'}
# {'Pedro', 'Julia'}
# {'Amanda', 'Carlos'}
# 6


# OBSERVAÇÃO:
# A ordem dos nomes exibidos nos conjuntos pode variar,
# pois sets não garantem uma ordem fixa.


# ============================================================
# FIM DA AULA 11 ex5
# ============================================================
