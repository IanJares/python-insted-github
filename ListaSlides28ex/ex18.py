def desconto(dia,**kwargs):
    valor = kwargs.get("valor",0)
    taxa = kwargs.get("taxa",0)
    couvert = kwargs.get("couvert",0)

    descontos = {
        "terça-feira": 0.10,
        "quarta-feira": 0.15,
        "quinta-feira": 0.20
    }

    desconto_dia = descontos.get(dia.lower(),0)
    valor_descontado = valor * (1 - desconto_dia)

    print(f'Conta S/ Taxas: {valor_descontado:.2f}')

    taxa_valor = valor_descontado * taxa
    total = valor_descontado + taxa_valor + couvert

    print("Conta C/ Taxas:")
    print(f"Rodízio: {valor_descontado:.2f}")
    print(f"Taxa Serviço: {taxa_valor:.2f}")
    print(f"Couvert: {couvert:.2f}")
    print(f"TOTAL R$: {total:.2f}")

desconto("quinta-feira", valor=99.90, taxa=0.10,couvert=15)