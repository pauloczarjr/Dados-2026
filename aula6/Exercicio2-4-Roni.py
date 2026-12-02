texto = input("Digite a palavra!")
texto_invertido = ""

for letra in texto:
    texto_invertido = letra + texto_invertido

if texto == texto_invertido:
    print(f"{texto} É palíndromo!")
else:
    print(f"{texto} não é palíndromo!")
