'''1)Analise a tupla
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
Faça um programa que informe:
Quantidade de elementos:
Maior número:
Menor número:
Soma:
Média:
Quantidade de pares:
Quantidade de ímpares:
Quantidade de números maiores que 20:
Quantidade de números menores que 10:
'''

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

maior = max(numeros)
menor = min(numeros)
soma = sum(numeros)
media = soma/len(numeros)
qtd_pares = [n for n in numeros if n % 2 == 0]
qtd_impar = [n for n in numeros if n % 2 == 1]
qtd_maior_20 = [n for n in numeros if n > 20]
qtd_menos_10 = [n for n in numeros if n < 10]


print(f"Quantidade de elementos: {len(numeros)}")
print(f"Maior número: {maior}")
print(f"Menor número: {menor}")
print(f"Soma: {soma}")
print(f"Média: {media}")
print(f"Quantidade de pares: {qtd_pares}")
print(f"Quantidade de ímpares: {qtd_impar}")
print(f"Quantidade de números maiores que 20: {qtd_maior_20}")
print(f"Quantidade de números menores que 10: {qtd_menos_10}")
    