import random

def sorteia(a):
    alunos = []
    for i in range(a):
        nome = input("Digite um nome: ")
        alunos.append(nome)

    escolhido = random.choice(alunos)
    print(f"O primeiro aluno(a) a apresentar será: {escolhido}")

sorteia(6)