'''1)Na lista abaixo retire os espaços e transforme em maiúsculo
produtos = ['Fogão',' Geladeira','Kindle','Som']
'''
'''produtos = ['Fogão',' Geladeira','Kindle','Som']

for i in range(len(produtos)):
    palavra = produtos.pop().upper().replace(" ","")
    produtos.insert(i,palavra)

print(produtos)'''

produtos = ['Fogão', ' Geladeira', 'Kindle', 'Som']

produtos = [p.replace(" ", "").upper() for p in produtos]

print(produtos)
