hora_normal = float(input('Digite as horass normais trabalhadas no ano:'))
hora_extra = float(input('Digite as horas extras trabalhadas no ano:'))

salario = hora_normal*10 + hora_extra*15
print(f'Valor salário anual: {salario:.2f}')
