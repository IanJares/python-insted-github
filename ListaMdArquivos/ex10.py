try:
    dia = int(input("Dia do mês para o pagamento: "))
    if dia <1 or dia > 31:
        raise ValueError("Dia inválido para pagamento.")
    print(f"Confirmado o dia {dia} para pagamento.")

except Exception as e:
    print(f"Erro: {e}")