def listamedia(a):
    if len(a) == 0:
        return 0
    return sum(a)/len(a)

valores = [10,20,30]
print(listamedia(valores))

