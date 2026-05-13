def pot (n1,n2,p):
    n1 = n1 ** p
    n2 = n2 ** p
    print(f'O valor da potênciação dos números,respectivamente é: {n1} e {n2}.')


a = int(input('Digite seu número 1: '))
b = int(input('Digite seu número 2: '))
pp = int(input('Agora a potência: '))
pot(a,b,pp)