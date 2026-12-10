
# ============================================================
# AULA PYTHON - INTRODUÇÃO ÀS FUNÇÕES
# Assunto: Criação e chamada de funções usando def
# ============================================================


# ------------------------------------------------------------
# 1. RESUMO
# ------------------------------------------------------------
# O código cria duas funções:
#
# 1) saudacao(): exibe a mensagem "teste".
# 2) mostrar_menu(): exibe quatro opções de um menu.
#
# Ao final, a função saudacao() é chamada duas vezes
# e a função mostrar_menu() é chamada uma vez.


# ------------------------------------------------------------
# 2. CÓDIGO ORIGINAL COMENTADO
# ------------------------------------------------------------

# Define uma função chamada saudacao
def saudacao():

    # Exibe a mensagem na tela
    print("teste")


# Define uma função chamada mostrar_menu
def mostrar_menu():

    # Exibe as opções disponíveis no menu
    print("1-Cadastrar")
    print("2-Alterar")
    print("3-Excluir")
    print("4-Consultar")


# Chama a função saudacao pela primeira vez
saudacao()

# Chama a função saudacao pela segunda vez
saudacao()

# Chama a função mostrar_menu
mostrar_menu()


# ------------------------------------------------------------
# 3. EXPLICAÇÃO DIDÁTICA - LINHA A LINHA
# ------------------------------------------------------------

# PRIMEIRA FUNÇÃO:
#
# def saudacao():
#
# def:
# Palavra reservada utilizada para criar uma função.
#
# saudacao:
# Nome escolhido para identificar a função.
#
# ():
# Parênteses que podem receber parâmetros.
# Neste exemplo, a função não recebe nenhum parâmetro.
#
# :
# Dois-pontos indicam o início do bloco de instruções.
#
# print("teste"):
# Exibe a palavra teste na tela.


# SEGUNDA FUNÇÃO:
#
# def mostrar_menu():
#
# Cria uma função chamada mostrar_menu.
#
# Os comandos print() exibem as quatro opções do menu.
# Cada print() apresenta uma informação em uma nova linha.


# CHAMADAS DAS FUNÇÕES:
#
# saudacao()
#
# Executa a função saudacao().
# Como ela foi chamada duas vezes, a mensagem "teste"
# aparece duas vezes na tela.
#
# mostrar_menu()
#
# Executa a função mostrar_menu(), apresentando as
# quatro opções disponíveis.


# ------------------------------------------------------------
# 4. SINTAXES IMPORTANTES DA MATÉRIA
# ------------------------------------------------------------

# A) CRIAR UMA FUNÇÃO
#
# Sintaxe:
#
# def nome_da_funcao():
#     instrução_1
#     instrução_2
#
# Exemplo:
#
# def saudacao():
#     print("Olá!")


# B) CHAMAR UMA FUNÇÃO
#
# Sintaxe:
#
# nome_da_funcao()
#
# Exemplo:
#
# saudacao()
#
# A função será executada quando for chamada.


# C) CRIAR UMA FUNÇÃO COM PARÂMETRO
#
# Sintaxe:
#
# def nome_da_funcao(parametro):
#     instrução
#
# Exemplo:

def cumprimentar(nome):
    print("Olá,", nome)


# Chama a função passando um argumento
cumprimentar("Paulo")


# D) FUNÇÃO COM MAIS DE UM PARÂMETRO
#
# Sintaxe:
#
# def nome_da_funcao(parametro1, parametro2):
#     instrução
#
# Exemplo:

def apresentar_pessoa(nome, idade):
    print("Nome:", nome)
    print("Idade:", idade)


# Passando dois argumentos para a função
apresentar_pessoa("Paulo", 39)


# E) FUNÇÃO COM RETURN
#
# O return é utilizado para devolver um resultado
# da função para quem a chamou.
#
# Sintaxe:
#
# def nome_da_funcao():
#     return resultado
#
# Exemplo:

def somar():
    return 10 + 5


# Armazena o resultado devolvido pela função
resultado = somar()

print("Resultado da soma:", resultado)


# ------------------------------------------------------------
# 5. CONCEITOS IMPORTANTES PARA REVISÃO
# ------------------------------------------------------------

# 1) FUNÇÕES (def)
# São blocos de código criados para executar tarefas específicas.
# Permitem reutilizar instruções sem precisar reescrevê-las.


# 2) PARÂMETROS
# São variáveis que recebem informações dentro da definição
# de uma função.
#
# Exemplo:
# def saudacao(nome):
#     print(nome)
#
# Nesse caso, nome é um parâmetro.


# 3) ARGUMENTOS
# São os valores enviados para a função durante sua chamada.
#
# Exemplo:
# saudacao("Paulo")
#
# "Paulo" é o argumento passado para a função.


# 4) CHAMADA DE FUNÇÃO
# É a instrução que executa uma função.
#
# Exemplo:
# saudacao()


# 5) INDENTAÇÃO
# São os espaços colocados antes das instruções.
# Em Python, normalmente utilizamos 4 espaços.
#
# A indentação indica quais instruções pertencem à função.
#
# Exemplo:
#
# def teste():
#     print("Olá!")
#
# O print está indentado e pertence à função teste.


# 6) RETURN
# Devolve um resultado produzido pela função.
#
# Exemplo:
#
# def calcular():
#     return 5 + 5
#
# resultado = calcular()
# print(resultado)
#
# Resultado: 10


# 7) PRINT()
# Exibe informações na tela.
#
# Sintaxe:
# print(valor)
#
# Exemplo:
# print("Olá, mundo!")


# ------------------------------------------------------------
# 6. DICA DE OURO - PONTO DE ATENÇÃO
# ------------------------------------------------------------

# CRIAR UMA FUNÇÃO NÃO SIGNIFICA EXECUTÁ-LA!
#
# Veja a diferença:

# Apenas cria a função:
#
# def saudacao():
#     print("Olá!")
#
# Para executar, precisamos chamar:
#
# saudacao()
#
# Uma função pode ser chamada várias vezes sem precisar
# reescrever seu conteúdo.
#
# Lembre-se:
#
# def       = cria a função
# ()        = recebe parâmetros ou realiza a chamada
# :         = inicia o bloco de instruções
# return    = devolve um resultado
# print()   = exibe uma informação na tela


# ------------------------------------------------------------
# 7. RESULTADO ESPERADO DO CÓDIGO ORIGINAL
# ------------------------------------------------------------

# teste
# teste
# 1-Cadastrar
# 2-Alterar
# 3-Excluir
# 4-Consultar


# ============================================================
# FIM DA AULA - FUNÇÕES EM PYTHON
# ============================================================
