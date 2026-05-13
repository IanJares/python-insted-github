numeros = [str(i) for i in range(1,100)]

with open ("crescente.txt","a") as arquivo:
    arquivo.write(";".join(numeros) + "\n")