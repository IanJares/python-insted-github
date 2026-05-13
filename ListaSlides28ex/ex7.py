#fiz o código desse exercício na lista de funcções e estou reaproveitando aqui
# prof, colocando em prática o reuso de códigos =).

def horas (a,b):
    horasv = b/a
    if a > 40:
        horas = a - 40
        vtotal = ((horasv*0.50+horasv) * horas) + b
        print(f'O valor total ficou em: R$ {vtotal:.2f}')
    else: print(f'O salário permanece o mesmo: R$ {b}')

cargahora = int(input('Qual a carga horária semanal do funcionário: '))
salariob = float(input('Agora, o salário base: '))
horas(cargahora,salariob)