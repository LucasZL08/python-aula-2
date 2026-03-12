salario = float(input('Digite seu salario: '))

if salario <= 1621:
    salario_d = salario * 0.075
    print('O salario com desconto é :',salario_d)
    desconto = salario - salario_d
    print(f'o valor do desconto foi : {desconto:.2f}')
    elif