# ATRIBUIÇÃO DE VARIÁVEIS

nome = "Ana"                  # String (texto)
idade = 25                    # Inteiro (int)
email = "ana@gmail.com"       # String (texto)

# salario = 5500.00           # Comentado: não será executado

ativo = False                 # Booleano (bool): verdadeiro ou falso

ESCOLA = "Escola EStadual D. Pedro II"
# Por convenção, nomes em maiúsculas representam constantes.


# ATRIBUIÇÃO MÚLTIPLA

altura, bairro, cidade, uf = 1.65, "Centro", "Petrópolis", "RJ"

# Cada variável recebe o valor correspondente, na mesma ordem.


# TIPAGEM DINÂMICA

altura = "1.85"

# A variável altura recebeu anteriormente um float (1.65).
# Agora recebeu uma string ("1.85").
# Python permite alterar o tipo de dado de uma variável.


# ATRIBUIÇÃO DE NOTAS

nota1 = 8
nota2 = 4

# CÁLCULO DA MÉDIA

media = (nota1 + nota2) / 2


# VARIÁVEIS PARA OPERAÇÕES MATEMÁTICAS

numero = 2
elevado = 3


# EXIBIÇÃO DOS VALORES

print(nome, idade, email, ativo, media, bairro, ESCOLA)


# IDENTIFICAÇÃO DOS TIPOS DE DADOS

print(type(nome), type(idade), type(ativo), type(media), type(bairro))


# POTENCIAÇÃO
# 2 elevado a 3

print(2**3)


# RESTO DA DIVISÃO (MÓDULO)

print(4 % 2)


# DIVISÃO NORMAL

print(10 / 4)


# DIVISÃO INTEIRA

print(10 // 4)