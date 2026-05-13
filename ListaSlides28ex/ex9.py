#mais uma vez utilizando o velho conhecimento chinês na reutilização
#de códigos, porém agora apenas acrescentei os impostos no cupom fiscal.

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

print(f'PIS    R$ {total*0.33:.2f}\n'
      f'COFINS R$ {total*0.20:.2f}\n'
      f'ICMS   R$ {total*0.17:.2f}\n'
      f'Total  R$ {total}')

