#Como acrescentar itens em uma lista
frutas = ["morango", "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"] #Forma direta mas menos correta
frutas.append("laranja") #Insere o elemento no final da lista
frutas.insert(0,"banana") #Você especifica a posição eem quee você quer inserir o item
frutas.append(input("Digite uma fruta: ")) #Inserindo com o input
frutas.remove("uva") #Para remover um item da lista o especificando. Caso tenha frutas iguais o comando eliminara a 1º ocorrência
frutas.pop() #Remove o ultimo
del frutas[1] #Remove
print(frutas)

