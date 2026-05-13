def cilindro(a,b):
    v = 3.14*(a**2)*b
    print(f'O volume de seu cilindro é: {v:.2f}')

n1 = float(input('Digite o valor do raio: '))
n2 = float(input('Agora, a altura: '))
cilindro(n1,n2)