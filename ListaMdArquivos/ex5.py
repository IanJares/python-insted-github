diminuindo = [str(i) for i in range(100,0,-1)]

with open ("decrescente.txt","w") as arquivo:
        arquivo.write("\n ".join(diminuindo)  + "")