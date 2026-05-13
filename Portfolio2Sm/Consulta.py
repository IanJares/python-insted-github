from Prescricao import Prescricao

class Consulta:

    #Representa uma Consulta médica. Composta por uma Prescricao

    def __init__(self, data, pacienteObj):
        self.data = data
        self.paciente = pacienteObj
        self.prescricao = None

    def adicionarPrescricao(self, medicamentos):

        #Cria o objeto Prescricao dentro do objeto Consulta

        self.prescricao = Prescricao(medicamentos)

    def __str__(self):
        info = f"Consulta em {self.data} com Paciente: {self.paciente.nome}"
        if self.prescricao:
            info += f"\n   - {self.prescricao.exibirPrescricao()}"
        return info