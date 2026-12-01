nome = input("Nome do cliente: ")
saldo = float(input("Digite o saldo do cliente: "))
saque = float(input("Digite o valor do saque: "))

if saque <=0:
    print("Valor do saque Inválido")
elif saque > saldo:
    print("Valor insufuciente para realizar o saque!")
else:
   #saldo = saldo - saque
   saldo -= saque
   print(f"Saque realizado com sucesso. \n{nome} seu saldo atual é R${saldo:.2f}")