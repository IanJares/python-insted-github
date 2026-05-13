def funcao_media(a):
    return print(sum(a) / len(a))

lista = []
for c in range(1,4):
    adiciona_lista = int(input("Número para lista: "))
    lista.append(adiciona_lista)
funcao_media(lista)