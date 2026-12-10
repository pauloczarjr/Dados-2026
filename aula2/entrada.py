# ENTRADA DE DADOS

# input() recebe informações digitadas pelo usuário.
# Por padrão, tudo que o input() recebe é do tipo str (texto).

nome = input("Digite o seu nome:")

# int() converte o valor recebido para número inteiro.
idade = int(input("Digite a sua idade:"))

# float() converte o valor recebido para número decimal.
altura = float(input("Digite sua altura:"))


# SAÍDA DE DADOS COM F-STRING

# O f antes das aspas permite inserir variáveis diretamente no texto.
# As variáveis são colocadas entre chaves {}.

print(f'{nome} tem {idade} anos de idade')


# VERIFICANDO OS TIPOS DE DADOS

# type() identifica o tipo de cada variável.

print(type(nome), type(idade), type(altura))


# FORMATAÇÃO DE TEXTO COM OPERADOR %

# %s = texto (string)
# %d = número inteiro (decimal inteiro)
# %.2f = número decimal com duas casas após a vírgula na exibição.

print("O nome do aluno é %s, ele tem a idade %d e a altura de %.2f" % (nome, idade, altura))