#TERNÁRIO
idade = int(input("Digite sua idade: "))
resposta = "Maior de idade" if idade >= 18 else "Menor de Idade"
print(resposta)

a=10
b=5
maior = a if a>b else b
print(f'Maior número: {maior}')

nota = 8
situação = 'Aprovado com louvor!' if nota >=9 else 'Aprovado' if nota>=7 else 'Reprovado'
print(situação)

if True:
    print('Imprima algo')
    print('teste')

#TESTE COM VALORES BOOLEANOS
ativo = True
if not ativo:
    print('inativado')
else:
    print('O recurso esta ok')