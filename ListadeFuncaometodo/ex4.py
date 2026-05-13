def maior(a,b,c):
    maior = 0
    if a > b and a > c: print(f'Maior número é {a}.')
    elif b > a and b > c: print(f'Maior número é {b}.')
    else: print(f'Maior número: {c}.')

n1 = int(input('Digite seu número 1: '))
n2 = int(input('Digite seu número 2: '))
n3 = int(input('Digite seu número 3: '))
maior(n1,n2,n3)
