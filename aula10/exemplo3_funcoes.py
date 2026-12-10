
# ============================================================
# EXEMPLO 03 - FUNÇÕES EM PYTHON
# Assuntos: return, parâmetros nomeados e valores padrão
# ============================================================


# ------------------------------------------------------------
# 1. FUNÇÃO COM RETURN
# ------------------------------------------------------------

# Recebe três parâmetros e devolve o resultado da soma
def soma(a, b, c):

    # Outra maneira de escrever:
    # resultado = a + b + c
    # return resultado

    # Realiza a soma e devolve o resultado diretamente
    return a + b + c


# Armazena o resultado devolvido pela função
resultado = soma(20, 40, 10)

# Exibe o resultado armazenado
print(resultado)

# Executa a função diretamente dentro da f-string
print(f"Resultado: {soma(20, 30, 10)}")


# ------------------------------------------------------------
# 2. PARÂMETROS NOMEADOS (KEYWORD ARGUMENTS)
# ------------------------------------------------------------

# Define uma função com dois parâmetros
def cadastro(nome: str, idade: int):

    # Exibe o nome e a idade recebidos
    print(nome, idade)


# Passa os argumentos identificando os parâmetros pelo nome.
# A ordem pode ser diferente da definição da função.
cadastro(idade=20, nome="Roberto")


# ------------------------------------------------------------
# 3. PARÂMETROS COM VALOR PADRÃO (DEFAULT)
# ------------------------------------------------------------

# Define "Visitante" como valor padrão do parâmetro nome
def saudar(nome="Visitante"):

    # Exibe o nome recebido ou o valor padrão
    print(nome)


# Sem argumento, utiliza o valor padrão "Visitante"
saudar()

# Com argumento, utiliza o nome informado
saudar("Roni")


# ============================================================
# 4. SINTAXES PARA CONSULTA
# ============================================================

# FUNÇÃO COM RETORNO:
#
# def nome_funcao(parametros):
#     return resultado
#
# PARÂMETROS NOMEADOS:
#
# nome_funcao(parametro2=valor2, parametro1=valor1)
#
# PARÂMETROS COM VALOR PADRÃO:
#
# def nome_funcao(parametro="valor padrão"):
#     instrucoes
#
# CHAMADA SEM INFORMAR O ARGUMENTO:
#
# nome_funcao()
#
# CHAMADA INFORMANDO UM NOVO VALOR:
#
# nome_funcao("Novo valor")


# ============================================================
# 5. EXEMPLO DE PARÂMETRO OBRIGATÓRIO E PADRÃO
# ============================================================

# Parâmetros obrigatórios devem vir antes dos que possuem
# valores padrão.
def apresentar(nome, idade=18):
    print(f"Nome: {nome}")
    print(f"Idade: {idade}")


# Utiliza a idade padrão (18)
apresentar("Carlos")

# Substitui a idade padrão pelo valor informado (25)
apresentar("Maria", 25)


# ============================================================
# 6. RESULTADO ESPERADO NO TERMINAL
# ============================================================

# 70
# Resultado: 60
# Roberto 20
# Visitante
# Roni
# Nome: Carlos
# Idade: 18
# Nome: Maria
# Idade: 25


# ============================================================
# FIM DA EXEMPLO 3
# ============================================================
