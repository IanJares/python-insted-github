class ContaCorrente:
    def __init__(self, nome, cpf, numero, saldo=0.0):
        self.nome = nome
        self.cpf = cpf
        self.numero = numero
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        else:
            print("O valor do depósito deve ser positivo.")

    def sacar(self, valor):
        if valor <= 0:
            print("O valor do saque deve ser positivo.")
        elif valor > self.saldo:
            print("Saldo insuficiente para realizar o saque.")
        else:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso.")

    def imprimir_saldo(self):
        print(f"Conta: {self.numero} | Cliente: {self.nome}")
        print(f"Saldo atual: R${self.saldo:.2f}")

class Funcionario:
    def __init__(self, nome, sobrenome, horas_trabalhadas, valor_hora):
        self.nome = nome
        self.sobrenome = sobrenome
        self.horas_trabalhadas = horas_trabalhadas
        self.valor_hora = valor_hora

    def nome_completo(self):
        print(f"Nome completo: {self.nome} {self.sobrenome}")

    def calcular_salario(self):
        salario = self.horas_trabalhadas * self.valor_hora
        print(f"Salário do mês: R${salario:.2f}")

    def incrementar_horas(self, valor):
        self.valor_hora += valor
        print(f"Novo valor por hora: R${self.valor_hora:.2f}")