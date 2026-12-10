# ENTRADA DE DADOS

# input() recebe o valor digitado pelo usuário.
# float() converte o valor para número decimal.

numero = float(input('Digite um número:'))


# CONVERSÃO DE METROS PARA CENTÍMETROS

# Multiplicamos por 100, pois 1 metro equivale a 100 centímetros.

print(f'Convertido para cm: {numero * 100}')


# CONVERSÃO DE METROS PARA MILÍMETROS

# Multiplicamos por 1000, pois 1 metro equivale a 1000 milímetros.

print(f'Convertido para mm: {numero * 1000}')