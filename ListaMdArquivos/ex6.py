class Aluno:
    def __init__(self,nome="",ra="",email="",curso="",turma=""):
        self.nome = nome
        self.ra = ra
        self.email = email
        self.curso = curso
        self.turma = turma

    def  cadastrar_aluno(self):
        self.nome  = str(input("Digite o nome do aluno: "))
        self.ra    = str(input("Digite o ra do aluno "))
        self.email = str(input("Digite o email do aluno: "))
        self.curso = str(input("Digite o curso do aluno: "))
        self.turma = str(input("Digite o turma do aluno: "))
        return f"{self.nome} - {self.ra} - {self.email} - {self.curso} - {self.turma}"


    def listar_alunos(self):
        print(f"Nome: {self.nome}")
        print(f"Ra: {self.ra}")
        print(f"E-mail: {self.email}")
        print(f"Curso: {self.curso}")
        print(f"Turma: {self.turma}")
        return

    def remover_aluno(self):
        delete_ra = str(input("Digite o RA do aluno a ser removido: "))
        if delete_ra == str(self.ra):
            self.ra = None
            print("Aluno removido com sucesso! ")
        else: print("Aluno não encontrado, tente novamente.")

opcao = -1
i = 0
aluno = Aluno()

while opcao != 0:
    print("Menu: ")
    print("Cadastrar aluno (1) ")
    print("Listar alunos (2) ")
    print("Remover aluno (3) ")
    print("Para encerrar o programa digite 0.")
    opcao = int(input("Digite sua opção: "))

    if opcao == 0: print("Muito obrigado. Volte sempre!")

    if opcao == 1:
        cadastro = aluno.cadastrar_aluno()
        with open("alunos.txt", "a") as arquivo:
            arquivo.write(cadastro+"\n")

    elif opcao == 2:
        ra_encontrar = input("Digite o RA do aluno desejado: ")
        if ra_encontrar in aluno.ra:
            aluno.listar_alunos()
        else: print("RA não encontrado, tente novamente.")

    elif opcao == 3:
            aluno.remover_aluno()














