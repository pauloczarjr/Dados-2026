dia_semana = int(input('Digite o nº do dia da semana: '))

match dia_semana:
    case 1:
        print('Domingo')
    case 2:
        print('Segunda')
    case 3:
        print('Terça-feira')
    case 4:
        print('Quarta-feira')
    case 5:
        print('Quinta-feira')
    case 6:
        print('Sexta-feira')
    case 7:
        print('Sábado')
    case _:
        print('Dia Inválido')

