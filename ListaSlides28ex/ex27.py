class Carro:
    def __init__(self, marca, modelo, cor, ano, valor, consumo, nivel=0):
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
        self.valor = valor
        self.consumo = consumo
        self.nivel = nivel

    def abastecer(self, litros):
        if litros > 0:
            self.nivel += litros
            print(f"Abastecido com {litros} litros. Nível atual: {self.nivel} L")
        else:
            print("Quantidade de litros inválida.")

    def andar(self, distancia):
        if distancia <= 0:
            print("A distância deve ser positiva.")
            return

        litros_necessarios = distancia / self.consumo
        if litros_necessarios <= self.nivel:
            self.nivel -= litros_necessarios
            print(f"O carro andou {distancia} km e consumiu {litros_necessarios:.2f} L.")
        else:
            print("Combustível insuficiente para percorrer essa distância.")

    def verificar_nivel(self):
        print(f"Nível atual de combustível: {self.nivel:.2f} L")

    def calcular_imposto(self):
        ipva = self
