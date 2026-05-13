frase = ("não sei","manga","abóbra"
         )

conteudo = ""
for i in range(len(frase)):
    conteudo = (f"{conteudo}" + f"{frase[i]} \n")
with open("frase.txt","w") as arquivo:
    arquivo.write(conteudo)


