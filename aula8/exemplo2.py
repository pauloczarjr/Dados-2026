try:
    numeros = [20,40,19]
    print(numeros[3])
except IndexError:
    print("Tentativa de acesso a um indice fora da faixa do vetor!")
finally:
    print("Fechar os arquivos, encerrar conexão com banco de dados.")
print("Fim de programa!")

