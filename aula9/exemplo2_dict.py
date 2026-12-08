
# ============================================================
# DICIONÁRIOS (DICTIONARY)
# ============================================================

# São estruturas de dados que armazenam informações em pares
# de CHAVE e VALOR.
#
# Cada chave identifica um valor, permitindo acessar, adicionar,
# alterar ou remover informações.
#
# São definidos utilizando chaves {}.
#
# Exemplo:
# aluno = {"nome": "Carlos", "idade": 25}


# ============================================================
# JSON (JavaScript Object Notation)
# ============================================================

# É um formato leve de representação, armazenamento e troca de
# dados, muito utilizado para enviar e receber informações
# entre sistemas e APIs.
#
# Sua estrutura é semelhante à de um dicionário Python,
# utilizando pares de chave e valor.
#
# É independente de linguagem de programação, podendo ser
# utilizado em Python, JavaScript e outras linguagens.
#
# DIFERENÇA:
# Dicionário é uma estrutura de dados do Python.
# JSON é um formato de representação e troca de dados.
#
# Exemplo de JSON:
# {
#     "nome": "Carlos",
#     "idade": 25
# }
#
# O Python possui o módulo json para trabalhar com esse formato.


# ============================================================
# DICIONÁRIOS ANINHADOS (NESTED DICTIONARIES)
# ============================================================

# São dicionários dentro de outros dicionários.
# Permitem organizar informações em diferentes níveis.
#
# Também podemos armazenar listas dentro de dicionários.


# Dicionário principal que armazena os usuários
usuarios = {

    # Primeiro usuário
    "usuario_01": {
        "nome": "Carlos",

        # Dicionário dentro do usuário para armazenar contatos
        "contato": {
            "email": "carlos@gmail.com",
            "cidade": "Petrópolis"
        },

        # Lista dentro do usuário para armazenar as notas
        "notas": [9.5, 10.0, 9.0],
    },

    # Segundo usuário
    "usuario_02": {
        "nome": "Adriana",

        # Outro dicionário com informações de contato
        "contato": {
            "email": "adriana@gmail.com",
            "cidade": "Rio de Janeiro"
        },

        # Lista com as notas da Adriana
        "notas": [5.5, 8.0, 9.0],
    }
}


# ============================================================
# ACESSANDO INFORMAÇÕES DO DICIONÁRIO
# ============================================================

# Acessando o e-mail do segundo usuário.
# Utilizamos as chaves em sequência para chegar até o e-mail.
print(usuarios["usuario_02"]["contato"]["email"])


# Acessando os dados de contato do primeiro usuário com get().
# O método get() permite consultar uma chave do dicionário.
print(usuarios.get("usuario_01").get("contato"))


# ============================================================
# MÉTODO get()
# ============================================================

# Permite acessar valores de um dicionário por meio de uma chave.
#
# Sintaxe:
# dicionario.get("chave", "valor padrão")
#
# Se a chave existir, retorna seu valor.
# Se a chave não existir, retorna None, caso nenhum valor padrão
# tenha sido informado.
# Se um valor padrão for informado, retorna esse valor quando
# a chave não for encontrada.


# Procurando a chave telefone no primeiro usuário.
# Como ela não existe, será exibida a mensagem definida como padrão.
print(usuarios.get("usuario_01").get(
    "telefone",
    "Não existe telefone no dicionário"
))


# Outra forma mais segura de utilizar get() em dicionários aninhados.
# Se usuario_01 não existir, o primeiro get() retorna um dicionário vazio {}.
# Assim, evitamos um erro ao tentar acessar o segundo dicionário.
print(usuarios.get("usuario_01", {}).get(
    "telefone",
    "Telefone não cadastrado"
))


# ============================================================
# MÉTODO append()
# ============================================================

# O método append() adiciona um novo elemento ao final de uma lista.
#
# Acessamos primeiro o usuário, depois sua lista de notas
# e, por último, adicionamos a nova nota.

usuarios["usuario_01"]["notas"].append(8.0)


# Exibindo a lista de notas atualizada do primeiro usuário.
print(usuarios["usuario_01"]["notas"])


# ============================================================
# MÉTODOS IMPORTANTES DOS DICIONÁRIOS
# ============================================================

# keys(): retorna somente as chaves do dicionário.
print(usuarios["usuario_01"].keys())


# values(): retorna somente os valores do dicionário.
print(usuarios["usuario_01"].values())


# items(): retorna os pares de chave e valor.
print(usuarios["usuario_01"].items())


# Podemos utilizar um FOR para percorrer as chaves e os valores.
# A primeira variável recebe a chave.
# A segunda variável recebe o valor.

for chave, valor in usuarios["usuario_01"].items():
    print(chave, valor)


# ============================================================
# RESUMO PARA ESTUDO
# ============================================================

# dicionario["chave"]  -> Acessa um valor pela chave.
# .get("chave")        -> Consulta uma chave com segurança.
# .keys()              -> Retorna as chaves.
# .values()            -> Retorna os valores.
# .items()             -> Retorna chaves e valores.
# .append(valor)       -> Adiciona um elemento ao final de uma lista.
