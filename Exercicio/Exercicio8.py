'''8) Um motorista deseja colocar no seu tanque X reais de gasolina. 
Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento, e
exibir quantos litros ele conseguiu colocar no tanque.'''

valor_gas = float(input('Quantos reais deseja abastecer?'))
preco_gas = 6.70

calculo = float(valor_gas / preco_gas)
print(f'Litros abastecidos {calculo:.3f} L')
