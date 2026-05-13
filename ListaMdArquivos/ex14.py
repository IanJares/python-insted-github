try:
    produto = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))

except ValueError:
    print("Valor inserido não é correto para produtos, tente novamente.")