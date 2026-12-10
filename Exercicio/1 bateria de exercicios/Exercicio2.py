'''2) Criar um algoritmo que receba quatro notas e calcule a média. Se a média for maior que 7 deverá ser exibida a mensagem aprovado
caso contrário deverá ser exibida a mensagem reprovado.'''

nota1 = float(input('Inserir nota 1:'))
nota2 = float(input('Inserir nota 2:'))
nota3 = float(input('Inserir nota 3:'))
nota4 = float(input('Inserir nota 4:'))

media = (nota1 + nota2 + nota3 +nota4)/4

if media >=7:
    print('Aprovado')
else:
    print('Reprovado')

