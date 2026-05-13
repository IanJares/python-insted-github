class Pessoa:
    def __init__(self,nome,idade,endereco):
        self.nome = nome
        self.idade = idade
        self.endereco = endereco

    def mostrar_nome(self):
       print(f"Nome: {self.nome}")

    def alterar_idade(self,novaidade):
        self.idade = novaidade
        print(f"Alteração realizada com sucesso! Idade: {self.idade}")

    def alterarendereco(self,novoendereco):
        self.endereco = novoendereco
        print(f"Alteração realizada com sucesso! Endereço: {self.endereco}")



nome1 = input("Nome: ")
idade1 = input("Idade: ")
endereco1 = input("Endereço: ")
pessoa = Pessoa(nome1,idade1,endereco1)
pessoa.mostrar_nome()
pessoa.alterar_idade(30)
pessoa.alterarendereco(endereco1)


