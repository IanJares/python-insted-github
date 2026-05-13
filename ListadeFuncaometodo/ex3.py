def horas (a,b,c):
    a = (a * 60) * 60
    b = b * 60
    print(f'Horas em segundos: {a} e minutos em segundos: {b}, segundos: {c}')




h = int(input('Horas: '))
m = int(input('Minutos : '))
s = int(input('Segundos: '))
horas(h,m,s)
