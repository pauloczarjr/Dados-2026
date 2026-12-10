# ENTRADA DE DADOS

# Recebe a quantidade de horas normais trabalhadas no ano.
# float() permite informar valores inteiros ou decimais.
hora_normal = float(input('Digite as horas normais trabalhadas no ano:'))

# Recebe a quantidade de horas extras trabalhadas no ano.
hora_extra = float(input('Digite as horas extras trabalhadas no ano:'))


# CÁLCULO DO SALÁRIO ANUAL

# Cada hora normal vale R$ 10,00.
# Cada hora extra vale R$ 15,00.
# Multiplicamos as horas pelos respectivos valores e somamos os resultados.

salario = hora_normal * 10 + hora_extra * 15


# EXIBIÇÃO DO RESULTADO

# :.2f formata o resultado com duas casas decimais.

print(f'Valor do salário anual: R$ {salario:.2f}')
