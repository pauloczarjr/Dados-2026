nome = input("Digite seu nome: ")
nota1 = float(input("Digite a 1° nota: "))
nota2 = float(input("Digite a 2° nota: "))
nota3 = float(input("Digite a 3° nota: "))
nota4 = float(input("Digite a 4° nota: "))
media = (nota1 + nota2 + nota3 + nota4)/4

if media >= 10 or media <= 0:
    print("Erro: O valor deve estar compreendido entre 0 e 10!")

elif media >= 7:
    print(f"{nome}, sua média é = {media:.2f}. Situação: Aprovado")

elif media >= 5:
    print(f"{nome}, sua média é = {media:.2f}. Situação: Recuperação")

else:
    print(f"{nome}, sua média é = {media:.2f}. Situação: Reprovado")