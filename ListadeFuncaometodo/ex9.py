def media (a,b,c,x):
    ma= (a+b+c)/3
    mp = (a*5+b*3+c*2)/10
    if x == 'A': print(f'A média aritmética das notas é: {ma:.1f}')
    elif x == 'P': print(f'A média ponderada das notas é: {mp:.1f}')

n1 = float(input('Digite a nota 1: '))
n2 = float(input('Digite a nota 2: '))
n3 = float(input('Digite a nota 3: '))
y = str(input('Para média Aritmética, digite "A";\n'
        'Média Ponderada, digite "P": ')).upper().strip()
media(n1,n2,n3,y)
