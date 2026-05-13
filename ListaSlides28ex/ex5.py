def imposto(a,b):
    b = b /100
    total = (a*b) + a
    return total

produto = float(input('Valor de compra: '))
imp = float(input('Taxas (%): '))
print(f'O total ficou em: R$ {imposto(produto,imp):.2f}')