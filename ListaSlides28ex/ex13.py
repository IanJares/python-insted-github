def funcao(a,b):
    lista = [b] * a
    return lista

quantidade = int(input('Quantidade de elementos: '))
padrao = str(input('Valor padrao: '))
print(funcao(quantidade,padrao))
