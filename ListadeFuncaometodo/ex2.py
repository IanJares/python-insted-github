def verifica(n1):
    if n1 >0:
        return 1
    elif n1 == 0:
        return 0
    else:
        return -1

n = int(input('Digite seu número: '))
if verifica(n) == 1: print('Positivo capitão.')
elif verifica(n) == 0: print("Zero, nulo!")
else: print("Negativo :/")