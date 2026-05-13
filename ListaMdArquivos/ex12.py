try:
    nome_arquivo = input("Digite o none do arquivo: ")
    with open (f"{nome_arquivo}","r") as arquivo:
        arquivo.read()
    print("Sucesso!")

except FileNotFoundError:
    print("Arquivo não encontrado.")
