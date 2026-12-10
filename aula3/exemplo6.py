# ENTRADA DE DADOS

# Recebe a hora informada pelo usuário.
# int() converte o valor para número inteiro.

hora = int(input('Digite a hora (0 a 23): '))


# VERIFICAÇÃO DOS HORÁRIOS

# HORÁRIO COMERCIAL:
# Das 8h às 12h OU depois das 14h até as 18h.
#
# O operador AND exige que as duas condições sejam verdadeiras.
# O operador OR permite que uma das duas condições seja verdadeira.

if (hora >= 8 and hora <= 12) or (hora > 14 and hora <= 18):
    print('Horário comercial')


# HORÁRIO DE ALMOÇO:
# Das 13h às 14h, incluindo os dois horários.

elif hora >= 13 and hora <= 14:
    print('Horário de almoço')


# FECHADO:
# Executa quando nenhuma das condições anteriores é verdadeira.

else:
    print('Fechado')
