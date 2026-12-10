
# ============================================================
# EXEMPLO 02 - FUNÇÕES EM PYTHON
# Assunto: Parâmetros, argumentos e variáveis locais
# ============================================================

# Define uma função com dois parâmetros do tipo string
def saudar(nome: str, nome2: str):

    # Exibe o primeiro argumento recebido
    print(nome)

    # Altera o valor do parâmetro nome localmente
    nome = "Rodrigo"

    # Exibe uma saudação utilizando f-string
    print(f"Olá, {nome}!")


# Cria duas variáveis do tipo string
teste_nome = "Roni"
outro_nome = "José"


# Primeira chamada: passa duas variáveis como argumentos
saudar(teste_nome, outro_nome)

# Segunda chamada: passa duas strings diretamente
saudar("João", "Marcos")

# Terceira chamada: passa dois números inteiros
# Python aceita os números mesmo com a anotação str
saudar(10, 20)


# ============================================================
# RESULTADO ESPERADO NO TERMINAL
# ============================================================

# Roni
# Olá, Rodrigo!
# João
# Olá, Rodrigo!
# 10
# Olá, Rodrigo!


# ============================================================
# OBSERVAÇÕES DESTA AULA
# ============================================================

# 1. Todas as chamadas agora fornecem os dois argumentos.

# 2. O parâmetro nome2 recebe o segundo argumento,
#    mas ainda não está sendo utilizado na função.

# 3. A variável outro_nome agora é utilizada na primeira chamada.

# 4. A alteração nome = "Rodrigo" acontece dentro da função.
#    Por isso, em todas as chamadas, a saudação utiliza Rodrigo.

# 5. A anotação : str não impede o recebimento de números.
# ============================================================
