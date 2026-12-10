
# ============================================================
# AULA 11 ex2 - PYTHON
# Assunto: Desempacotamento de argumentos com * e **
# ============================================================


# ------------------------------------------------------------
# 1. DICIONÁRIO COM OUTRO DICIONÁRIO INTERNO
# ------------------------------------------------------------

# Cria um dicionário com dados de um usuário
usuario = {
    "nome": "Mariana",
    "idade": 30,  # Vírgula necessária para separar os elementos
    "endereco": {
        "rua": "Rua Bingen",
        "bairro": "Bingen"
    }
}

# Acessa diretamente os valores pelas chaves
print(usuario["nome"], usuario["idade"])


# ------------------------------------------------------------
# 2. DESEMPACOTAMENTO DE DICIONÁRIO COM **
# ------------------------------------------------------------

# Define uma função com três parâmetros
def apresentar(nome, idade, endereco):

    # Exibe o nome e a idade
    print(nome)
    print(idade)

    # Acessa as informações do dicionário endereco
    print(endereco["rua"], endereco["bairro"])


# Chamada utilizando argumentos posicionais:
# apresentar(usuario["nome"], usuario["idade"], usuario["endereco"])

# Desempacota o dicionário em argumentos nomeados.
# As chaves do dicionário correspondem aos parâmetros da função.
apresentar(**usuario)


# ------------------------------------------------------------
# 3. DESEMPACOTAMENTO DE LISTA COM *
# ------------------------------------------------------------

# Cria uma lista com três números
numeros = [10, 40, 60]


# Define uma função que recebe três parâmetros
def somar(a, b, c):

    # Soma os três valores e exibe o resultado
    print(a + b + c)


# Desempacota a lista em três argumentos posicionais
somar(*numeros)


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# Mariana 30
# Mariana
# 30
# Rua Bingen Bingen
# 110


# ============================================================
# 4. SINTAXES NOVAS PARA CONSULTA
# ============================================================

# A) DESEMPACOTAR DICIONÁRIO COM **
#
# Sintaxe:
#
# funcao(**dicionario)
#
# Os valores são associados aos parâmetros pelos nomes das chaves.


# B) DESEMPACOTAR LISTA COM *
#
# Sintaxe:
#
# funcao(*lista)
#
# Os elementos são enviados como argumentos posicionais,
# seguindo a ordem da lista.


# ============================================================
# FIM DA AULA 11 ex2
# ============================================================
