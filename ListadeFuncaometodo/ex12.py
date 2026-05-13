import math
def tempo(minu):
    if minu <= 15:
        return 0
    elif minu <= 60:
        return 9
    else:
        horasextras = math.ceil((minu - 60) / 60)
        return 9 + horasextras * 1.5

minu = int(input('Quantos minutos marca o ticket: '))
total = tempo(minu)
print(f'O total ficou em: {total}')
