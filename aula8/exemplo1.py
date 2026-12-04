try:
    numero = int(input("Digite um número: "))
    print(60/numero) #caso digite 0 o código é abortado caindo na except:
    print("Continuação do programa...")
except ZeroDivisionError:
    print("Não é possível dividir por zero!")
except ValueError:
    print("Caracteres inválidos na entrada de dados!")
except Exception:
    print:("Ocorreu um erro inesperado!")
print("Fim do programa!")
