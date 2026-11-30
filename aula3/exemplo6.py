hora = int(input('Digite a hora (0 a 23): '))

# SE A HORA ESTIVER ENTRE 8 E 12
# HORÁRIO COMERCIAL
# SE A HORA ESTIVER ENTRE 13 E 14
# HORÁRIO DE ALMOÇO

if hora >=8 and hora <=12 or hora >14 and hora <=18 :
    print('Horário comercial')
elif hora >=13 and hora <=14 :
    print('Horário de almoço')
else :
    print('Fechado')
