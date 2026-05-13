class Aluno_Academia:
    def __init__(self, nome, idade, peso, altura, mensalidade=120.0):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura
        self.mensalidade = mensalidade

    def calcular_IMC(self):
        imc = self.peso / (self.altura ** 2)
        return imc

    def obter_valor_mensalidade(self):
        if self.idade < 18:
            return self.mensalidade * 0.8
        return self.mensalidade
