class Aluno:
    def __init__(self, nome, ra, nota1, nota2, nota3, nota4):

        self.nome = nome
        self.ra = ra
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.nota4 = nota4

    def calcular_media(self):

        media = (self.nota1 + self.nota2 + self.nota3 + self.nota4) / 4
        return media

    def mostrar_situacao(self):
        media = self.calcular_media()
        if media >= 7:
            return f"APROVADO (Média: {media:.2f})"
        elif 5 <= media < 7:
            return f"EXAME (Média: {media:.2f})"
        else:
            return f"REPROVADO (Média: {media:.2f})"



a1 = Aluno("Maria", "2023001", 6.5, 7.0, 8.0, 9.0)
a2 = Aluno("João", "2023002", 4.0, 5.0, 6.0, 4.5)
a3 = Aluno("Ana", "2023003", 5.5, 6.0, 5.0, 6.5)

print(a1.mostrar_situacao())
print(a2.mostrar_situacao())
print(a3.mostrar_situacao())