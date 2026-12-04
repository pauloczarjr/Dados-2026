numeros = [10,4,9,10,5,4,30,20]
nums = list(set(numeros))#Retira itens repetidos mas não altera a lista original

print(nums)

cores = ["Verde","Azul","Amarelo","Preto","Branco"]
cores2 = ["Rosa","Marrom","Cinza","Laranja"]
cores3 = cores
print(sorted(cores)) #Ordena a lista. Não altera a lista original.

print(id(cores))
print(id(cores2))
print(id(cores3))

'''cores.sort()
print(cores) #Ordena alterando a lista original.'''