def financiamento(veiculo,entrada,taxa_juros,parcela):
    total = veiculo - entrada
    taxa_juros = taxa_juros/100
    juros = 0
    totalparcela = 0

    for c in range(parcela):
        total = total +  (total * taxa_juros)
        juros = juros + (total * taxa_juros)
        totalparcela = total / parcela
    print(f'Total do financiamento: {total:.2f}\n'
          f'Juros totais do financiamento: {juros:.2f}\n'
          f'Valor de cada parcela: {totalparcela:.2f}\n')

veic = float(input('Valor do veículo: '))
entr = float(input('Valor do entrada: '))
juro = float(input('Valor do juros: '))
parce = int(input('Quantas vezes parcelar: '))
financiamento(veic,entr,juro,parce)

        


