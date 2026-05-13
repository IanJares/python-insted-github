class Prescricao:

    #Representa uma Prescrição médica. Componente de Consulta.

    def __init__(self, medicamentos):
        self.medicamentos = medicamentos
        print(" -> Prescricao criada com sucesso.")

    def exibirPrescricao(self):
        return f"Medicamentos Prescritos: {', '.join(self.medicamentos)}"