def kwh(a,b):
    return (a*b)/1000
def valor(c):
    return total * 0.50

potencia = int(input('Qual a potencia do seu aparlho em W: '))
tempo = int(input('Tempo ligado em horas: '))
total = kwh(potencia,tempo)

print(f'O valor total ficou em: R$ {valor(total)}')
#esse codigo fiz a pouco tempo, na lista anterior. Reeeeaproveitaaando!