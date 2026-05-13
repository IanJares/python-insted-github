def calculo_produtos(a):
    total = 0
    for c in range(0,50):
        total = 1.99 + total
        print(f'{c+1} - R$ {total:.2f}')

item = int(input('Quantos itens está levando: '))
calculo_produtos(item)