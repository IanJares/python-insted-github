try:
    temp = float(input("Temperatura em Celsius: "))
    print(f"conversao = {temp * 1.8 + 32}")

except ValueError:
    print("Valor inserido não é uma medida correta, tente novamente.")
