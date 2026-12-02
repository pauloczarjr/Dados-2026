#Estrutura enumerate usada junto com a estrutura de repetição
frutas = ["morango", "tangerina", "abacaxi", "uva"]

#for tradicional:
for i in range(len(frutas)): #O len mostra o tamanho da lista (mostrando o indice de cada item).
    print(i, frutas[i])

#usando o enumerate (O método mais usual.)
for indice, fruta in enumerate(frutas): #Neste método se declara 2 variaveis (indice e fruta)
    print(indice, fruta)