def pessoa(**kwargs):
    print("Data type of argument: ", type(kwargs))

    for chave,valor in kwargs.items():
        print(f"{chave} : {valor}")

dados = {
    "Primeiro nome": input ("Primeiro nome: "),
    "Sobrenome": input ("Sobrenome: "),
    "Email": input ("Email: "),
    "Telefone": input ("Telefone: "),
    "Idade": input ("Idade: "),
    "Pais": input ("País: ")



}
pessoa(**dados)