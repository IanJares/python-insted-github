try:
    notas = []
    for i in range(1,4):
      nota = float(input(f"Digite a nota {i}: "))
      notas.append(nota)

except:
    print("Digite números, outros tipos não serão aceitos.")