
# ============================================================
# DICIONÁRIOS (DICTIONARY)
# ============================================================

# Dicionários são estruturas de dados que armazenam informações
# em pares de CHAVE e VALOR.
#
# Cada chave identifica um valor dentro do dicionário.
#
# São utilizados quando precisamos organizar informações
# identificadas por nomes, como nome, idade, curso etc.
#
# São definidos utilizando chaves {}.
#
# Exemplo:
# aluno = {"nome": "Antônio", "idade": 25}


# ============================================================
# 1. CRIANDO UM DICIONÁRIO
# ============================================================

# Criando um dicionário chamado aluno.
# Cada informação possui uma chave e um valor correspondente.

aluno = {
    "nome": "Antônio",
    "idade": 25,
    "curso": "Programação"
}


# ============================================================
# 2. ACESSANDO VALORES DO DICIONÁRIO
# ============================================================

# Para acessar uma informação, utilizamos o nome da chave
# entre colchetes [].
#
# Neste exemplo, acessamos as chaves "idade" e "curso".
print(aluno["idade"], aluno["curso"])


# ============================================================
# 3. ALTERANDO E ADICIONANDO INFORMAÇÕES
# ============================================================

# Podemos alterar o valor de uma chave que já existe.
# Neste caso, estamos modificando o curso do aluno.

aluno["curso"] = "Programação em python"


# Também podemos adicionar novas informações ao dicionário.
# Como as chaves "peso" e "ativo" ainda não existem,
# o Python irá criá-las automaticamente.

aluno["peso"] = 80
aluno["ativo"] = True


# ============================================================
# 4. MÉTODO update()
# ============================================================

# O método update() permite adicionar várias informações
# de uma só vez ou atualizar valores de chaves existentes.
#
# Neste exemplo, estamos adicionando bairro e uf ao dicionário.

aluno.update({"bairro": "Centro", "uf": "RJ"})


# ============================================================
# 5. MÉTODO values()
# ============================================================

# O método values() retorna somente os VALORES do dicionário,
# sem mostrar as respectivas chaves.
#
# O FOR percorre cada valor armazenado.
#
# A variável "a" recebe um valor a cada repetição do laço.

for a in aluno.values():
    print(a)


# ============================================================
# 6. MÉTODO items()
# ============================================================

# O método items() retorna os pares de CHAVE e VALOR.
#
# Utilizamos duas variáveis no FOR:
#
# chave = recebe o nome da chave.
# valor = recebe o conteúdo armazenado naquela chave.
#
# O Python separa automaticamente cada par de informações.

print("\nChaves e valores:")

for chave, valor in aluno.items():
    print(chave, valor)


# ============================================================
# 7. MÉTODO get()
# ============================================================

# O método get() permite consultar o valor de uma chave.
#
# Diferentemente do acesso direto com colchetes [],
# o get() retorna None quando a chave não existe,
# caso nenhum valor padrão tenha sido definido.
#
# Neste exemplo, estamos consultando o nome do aluno.

print(aluno.get("nome"))


# ============================================================
# 8. CRIANDO UM DICIONÁRIO VAZIO
# ============================================================

# Também podemos criar um dicionário sem informações iniciais.
#
# Para isso, utilizamos chaves vazias {}.
#
# Posteriormente, podemos adicionar informações utilizando
# o nome das chaves entre colchetes.

aluno2 = {}


# ============================================================
# 9. CADASTRANDO INFORMAÇÕES COM input()
# ============================================================

# O input() permite receber informações digitadas pelo usuário.
#
# Cada informação será armazenada em uma chave do dicionário.
#
# IMPORTANTE:
# O input() já retorna uma informação do tipo string (texto).
# Por isso, utilizar str() neste caso é desnecessário.
#
# Para a idade, utilizamos int() para converter o texto recebido
# em um número inteiro.

aluno2["nome"] = str(input("Digite seu nome: "))
aluno2["idade"] = int(input("Digite a idade: "))
aluno2["curso"] = str(input("Digite o curso: "))


# ============================================================
# 10. EXIBINDO O DICIONÁRIO CADASTRADO
# ============================================================

# O print() exibe todas as informações armazenadas no dicionário.
#
# Os dados aparecem organizados em pares de chave e valor.

print(aluno2)


# ============================================================
# RESUMO DOS PRINCIPAIS MÉTODOS E COMANDOS
# ============================================================

# {}                 -> Cria um dicionário.
# dicionario["chave"] -> Acessa um valor pela chave.
# update()           -> Adiciona ou atualiza informações.
# values()           -> Retorna somente os valores.
# items()            -> Retorna pares de chaves e valores.
# get()              -> Consulta o valor de uma chave.
# input()            -> Recebe informações digitadas pelo usuário.
# str()              -> Converte um valor para texto.
# int()              -> Converte um valor para número inteiro.
# for                -> Percorre os elementos de uma estrutura.
