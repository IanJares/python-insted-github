def calc (a,b,x):
    if x == '+':
        soma = a + b
        print(f'A soma dos números é: {soma}')
    elif x == '-':
        menos = a - b
        print(f'A subtração dos números é: {menos}')
    elif x == '*':
        mult = a * b
        print(f'A multiplicação dos algarismos é: {mult}')

n1 = float(input('Digite o número 1: '))
n2 = float(input('Digite o número 2: '))
y = str(input('Digite "+" para soma\n'
        'Digite "-" para subtração\n'
        'Digite "*" para multiplicação\n'
        '->: '))
calc(n1,n2,y)
