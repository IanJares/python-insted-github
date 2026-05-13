def args(*arg):
    return (sum(arg))/len(arg)

valores = []
for c in range(1,4):
    variavel = float(input(f'Digite o valor {c}: '))
    valores.append(variavel)

print(f"total",args(*valores))
