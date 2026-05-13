class Clinica:

    def __init__(self, nome):
        self.nome = nome
        self.pacientes = []
        self.consultas = []

    def registrarPaciente(self, pacienteObj):
        #Adiciona um objeto Paciente
        self.pacientes.append(pacienteObj)
        print(f"\n[CLINICA]: Paciente {pacienteObj.nome} registrado na {self.nome}.")

    def registrarConsulta(self, consultaObj):
        #Adiciona um objeto Consulta
        self.consultas.append(consultaObj)
        print(f"[CLINICA]: Consulta de {consultaObj.paciente.nome} registrada.")

    def listarRegistros(self):

        #Retorna uma string contendo todos os registros formatados,
        #em vez de apenas imprimi-los.

        # 1. Cria a variável 'saida' para acumular o texto
        saida = "\n--- Registros da Clinica ---\n"

        saida += f"\n** {len(self.pacientes)} Pacientes Registrados:**\n"
        for p in self.pacientes:
            saida += f"- {p}\n"

        saida += f"\n** {len(self.consultas)} Consultas Registradas:**\n"
        for c in self.consultas:
            saida += f"{c}\n"

        saida += "----------------------------\n"

        #retorna a string acumulada, que será usada pelo Main.py
        return saida