funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

for f in funcionarios:
    print(f[1])

total = 0

for f in funcionarios:
    print(f[1])
    total += f[1]

print(f"\nTotal dos salários: R$ {total:.2f}")

'''OPÇÃO COM A FUNÇÃO SOMA
funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

total = sum(f[1] for f in funcionarios)

print(f'Total pago aos funcionários: R$ {total:.2f}')'''