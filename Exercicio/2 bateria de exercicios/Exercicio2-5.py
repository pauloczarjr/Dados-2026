'''5)Peça uma palavra ao usuário e conte quantas vogais ela possui.'''
palavra = input("Digite uma palavra: ").lower()
vogais = "aeiouáéíóúâêîôûàãõ"
total = 0

for letras in palavra:
    if letras in vogais:
        total += 1
print(f"A palavra {palavra} possui {total} vogais")