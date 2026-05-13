def peso_exc(a):

    total = 0
    pesoexcesso = 0

    for c in range(1,a+1):
        peixe = float(input(f'Peso do peixe {c} em KG: '))
        if peixe > 50:
            total = total + (peixe - 50) * 4
            pesoexcesso = pesoexcesso + (peixe - 50)

    print(f'O valor total do peso excedente é: {pesoexcesso}.\n'
          f'A multa total fica em R$ {total:.2f}.')

peixes = int(input('Olá, o sistema CalculaMulta está pronto para lhe servir.\n'
                   'Quantos peixes foram coletados: '))
peso_exc(peixes)