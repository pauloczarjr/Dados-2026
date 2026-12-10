# ENTRADA DE DADOS

# Recebe o número correspondente ao dia da semana.
# int() converte o valor digitado para número inteiro.

dia_semana = int(input('Digite o nº do dia da semana: '))


# ESTRUTURA DE SELEÇÃO MATCH / CASE

# O match verifica o valor armazenado na variável dia_semana.
match dia_semana:

    # Se o valor for 1, apresenta Domingo.
    case 1:
        print('Domingo')

    # Se o valor for 2, apresenta Segunda.
    case 2:
        print('Segunda')

    # Se o valor for 3, apresenta Terça-feira.
    case 3:
        print('Terça-feira')

    # Se o valor for 4, apresenta Quarta-feira.
    case 4:
        print('Quarta-feira')

    # Se o valor for 5, apresenta Quinta-feira.
    case 5:
        print('Quinta-feira')

    # Se o valor for 6, apresenta Sexta-feira.
    case 6:
        print('Sexta-feira')

    # Se o valor for 7, apresenta Sábado.
    case 7:
        print('Sábado')

    # O underline representa qualquer outro valor
    # que não tenha correspondido aos cases anteriores.
    case _:
        print('Dia Inválido')
