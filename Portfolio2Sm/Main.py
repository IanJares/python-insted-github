from Paciente import Paciente
from Clinica import Clinica
from Consulta import Consulta


 #Cria a Clinica
clinicaSaude = Clinica("Clinica Saude Total")

# Cria e Registra Pacientes
pacienteUm = Paciente("Maria da Silva", "P001")
pacienteDois = Paciente("Carlos Santos", "P002")

clinicaSaude.registrarPaciente(pacienteUm)
clinicaSaude.registrarPaciente(pacienteDois)

# Cria e Registra Consultas
consultaUm = Consulta("2025-11-15 10:00", pacienteUm)
consultaUm.adicionarPrescricao(["Ibuprofeno 400mg", "Repouso por 2 dias"])
clinicaSaude.registrarConsulta(consultaUm)

consultaDois = Consulta("2025-11-15 11:30", pacienteDois)
clinicaSaude.registrarConsulta(consultaDois)

# Obter os registros formatados
registros_para_salvar = clinicaSaude.listarRegistros()

print(registros_para_salvar)

#  Salvar os registros no arquivo 'registros_clinica.txt'
nome_arquivo = "registros_clinica.txt"

# utilizando try e except
try:
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        arquivo.write(registros_para_salvar)
    print(f"\n Dados salvos com sucesso no arquivo: **{nome_arquivo}**")
except IOError as e:
    print(f"\nErro ao salvar o arquivo: {e}")