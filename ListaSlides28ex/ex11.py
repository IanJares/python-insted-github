def argumentos(a):
    for i in range(len(str(a))):
        print(f'{i+1},{a[i]}\n')

lista = []
for c in range(4):
    argumento = str(input("Palavra: "))
    lista.append(argumento)
argumentos(lista)