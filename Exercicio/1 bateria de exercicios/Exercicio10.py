peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
imc = peso/altura**2

if imc < 18.5:
    print('Abaixo do peso normal')
elif imc >=18.5 and imc <=24.9:
    print('Peso normal')
elif imc >=25 and imc <=29.9:
    print('Excesso de peso')
elif imc >=30 and imc <=34.9:
    print('Obesidade classe I')
elif imc >=35 and imc <=39.9:
    print('Obesidade classe II')
elif imc >=40:
    print('Obesidade mórbida')
else:
    print('Erro: digite novamente:')