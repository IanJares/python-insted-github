import math

class Triangulo:
    def __init__(self, ladoA, ladoB, ladoC):
        self.ladoA = ladoA
        self.ladoB = ladoB
        self.ladoC = ladoC

    def calcular_perimetro(self):
        return self.ladoA + self.ladoB + self.ladoC

    def get_maior_lado(self):
        return max(self.ladoA, self.ladoB, self.ladoC)

    def calcular_area(self):
        # Fórmula de Heron
        p = self.calcular_perimetro() / 2  # semiperímetro
        area = math.sqrt(p * (p - self.ladoA) * (p - self.ladoB) * (p - self.ladoC))
        return area
