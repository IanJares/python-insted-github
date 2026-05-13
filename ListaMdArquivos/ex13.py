try:
    valor_total = float(input("Valor total escrito na comanda: "))
    total_pessoas = int(input("Quantidade de pessoas: "))
    if total_pessoas == 0 or total_pessoas != int(total_pessoas):
        raise ValueError ("Quantidade de pessoas inválida, insira novamente as informações.")
    print("Finalizando pedido...")

except Exception as e:
    print(e)