import datetime

class Agenda:
    def __init__(self, dia, mes, ano, anotacao=""):
        self.dia = dia
        self.mes = mes
        self.ano = ano
        self.anotacao = anotacao

    def validar_data(self):
        try:
            datetime.date(self.ano, self.mes, self.dia)
            print("Data válida.")
            return True
        except ValueError:
            print("Data inválida!")
            return False

    def anotar_tarefa(self, texto):
        self.anotacao = texto
        print("Tarefa anotada com sucesso.")

    def mostrar_anotacao(self):
        print(f"Data: {self.dia:02d}/{self.mes:02d}/{self.ano}")
        if self.anotacao:
            print(f"Anotação: {self.anotacao}")
        else:
            print("Nenhuma anotação para esta data.")
