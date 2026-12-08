pessoa = ("João",23,"Solteiro",("Programador","Java"))
print(type(pessoa)) #Retorna o tipo de dados
print(len(pessoa)) #len retorna o tamanho da tupla.
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3][0])

print(id(pessoa)) # Mostra o endereço de memória onde está localizada a informação
pessoa_antiga = pessoa # Para voltar a ter acesso a tupla natiga se criou esta variável
pessoa = pessoa + ("joao@gmail.com",)# Colocar a virgula (obrigatório) o Python entende que é uma tupla de um elemento só. 
print(id(pessoa))
#A tupla é imutavél ao acrescentar novas dados ele cria uma nova tupla mas não altera a original.

'''codigo Roni
pessoa = ("João",23,"Solteiro",("Programador","Java"))
#           0     1    2              3
#                                       0         1                   
#o type retorna do tipo de dados   
print(type(pessoa))
#o len retorna o tamanho da lista ou tupla
print(len(pessoa))
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3][0])

print(id(pessoa))
pessoa_antiga = pessoa
pessoa = pessoa + ('joao@gmail.com',)
print(id(pessoa))
print(pessoa_antiga)
print(pessoa)'''