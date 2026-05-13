try:
    def saque(saldo,valor):
        if saldo < valor:
            raise Exception("Saldo insuficiente")
        print("O saque pode ser realizado. Aguarde alguns instantes...")

    saldo1 = float(input("Digite o seu saldo: "))
    valor1 = float(input("Digite o valor do saque: "))
    saque(saldo1,valor1)

except Exception as e:
    print(f"Erro: {e}")