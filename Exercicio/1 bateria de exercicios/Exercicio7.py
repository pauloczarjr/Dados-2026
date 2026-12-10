'''7) A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. Cada pãozinho custa R$ 0,50 e a broa custa
R$ 5,00. Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto deve guardar numa conta de poupança
(10% do total arrecadado). Você foi contratado para fazer os cálculos para o dono. Com base nestes fatos, faça um algoritmo para ler as quantidades de
pães e de broas, e depois calcular os dados solicitados.'''

valorpao = 0.50
valorbroa = 5.00
qtdpao = int(input('Digitar a quantidade de pão vendido: ' ))
qtdbroa = int(input('Digitar a quantidade de broa vendida: '))

vendapao = float(valorpao*qtdpao)
vendabroa = float(valorbroa*qtdbroa)

totalvenda = float(vendapao+vendabroa)
print(f'Hoje o total de vendas: R$ {totalvenda:.2f}'.replace(".",","))
print(f'Para poupança R$ {totalvenda*0.10:.2f}'.replace(".",","))