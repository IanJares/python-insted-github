class Paciente:

    #Representa um Paciente.

    def __init__(self, nome, idPaciente):
        self.nome = nome
        self.idPaciente = idPaciente
        print(f"Paciente {self.nome} (ID: {self.idPaciente}) criado.")

    def __str__(self):
        # Exibe a informação do paciente
        return f"Paciente: {self.nome}, ID: {self.idPaciente}"