
# TRABALHO EM GRUPO - RESERVA DE ASSENTOS

filas = 10
colunas = 12
preco = 25.00
total_assentos = filas * colunas

# Cria uma lista com 120 assentos livres
assentos = [0] * total_assentos


# FUNÇÃO PARA MOSTRAR OS ASSENTOS
def mostrar_assentos(assentos):

    print("\n========== MAPA DE ASSENTOS ==========")

    # Exibe os números das colunas
    print("       ", end="")

    for coluna in range(1, colunas + 1):
        print(f"{coluna:2}", end=" ")

    print()

    # Exibe as filas e os assentos
    for i in range(filas):

        print(f"Fila {i + 1:2}: ", end="")

        for j in range(colunas):

            indice = i * colunas + j

            print(f"{assentos[indice]:2}", end=" ")

        print()

    print("0 = Livre | 1 = Reservado")
    print("=======================================")


# FUNÇÃO PARA MOSTRAR O RELATÓRIO FINAL
def relatorio(assentos):

    reservados = assentos.count(1)
    livres = assentos.count(0)

    percentual_reservados = reservados / total_assentos * 100
    percentual_livres = livres / total_assentos * 100

    arrecadacao = reservados * preco

    print("\n========== RELATÓRIO FINAL ==========")

    print(f"Total de assentos: {total_assentos}")

    print(f"Assentos reservados: {reservados}")
    print(f"Percentual reservado: {percentual_reservados:.2f}%")

    print(f"Assentos livres: {livres}")
    print(f"Percentual livre: {percentual_livres:.2f}%")

    print(f"Total arrecadado: R$ {arrecadacao:.2f}")

    print("=====================================")


# EXIBE TODOS OS ASSENTOS NO INÍCIO
mostrar_assentos(assentos)


# INÍCIO DAS RESERVAS
while True:

    linha = int(input("\nDigite a fila (negativo para encerrar): "))

    if linha < 0:
        break

    if linha < 1 or linha > filas:
        print("Fila inválida!")
        continue

    coluna = int(input("Digite a coluna: "))

    if coluna < 0:
        break

    if coluna < 1 or coluna > colunas:
        print("Coluna inválida!")
        continue

    # Calcula a posição do assento na lista
    indice = (linha - 1) * colunas + (coluna - 1)

    # Verifica se o assento está livre
    if assentos[indice] == 0:

        assentos[indice] = 1

        print("\nAssento reservado com sucesso!")

    else:

        print("\nEsse assento já está reservado!")

    # Exibe o mapa atualizado após a tentativa
    mostrar_assentos(assentos)


# EXIBE O RELATÓRIO FINAL
relatorio(assentos)

print("Programa encerrado!")
