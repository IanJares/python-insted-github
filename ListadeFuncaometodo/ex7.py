def conversao (a):
    convertido =  a * (9/5) + 32
    print(f'A conversão resultou em {convertido:.1f}F')

C = float(input('Digite os graus em C: '))
conversao(C)