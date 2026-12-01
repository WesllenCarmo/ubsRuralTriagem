# Projeto UBS Rural
class Paciente:
    def __init__(self, nome, idade, condicao):
        self.nome = nome
        self.idade = idade
        self.condicao = condicao

    def apresentar(self):
        return f"Nome: {self.nome} | Idade: {self.idade} anos | Condição: {self.condicao} |"

fila_prioritaria = []
fila_comum = []

COND_IDADE = 60
CONDICIONAIS = ["gestante", "gravida", "diabetico"]

def cadastrarPacientes():
        print("Cadastro de pacientes:")

        while True:
            nome = input("Digite o nome: ").strip().title()
            nome_sem_espaco = nome.replace(" ", "")

            if not nome:
                print("Erro: Por favor, digite o seu nome.")
            elif len(nome_sem_espaco) < 2:
                print("Erro: Por favor, digite um nome com mais de 1 letra.")
            elif not nome_sem_espaco.isalpha():
                print("Erro: O nome não pode conter números ou símbolos especiais.")
            else:
                break

        while True:
            try:
                idade = int(input("Digite a idade: "))
                if 0 <= idade <= 130:
                    break
                print("Erro: A idade precisa ser entre 0 e 130.")
            except ValueError:
                print("Erro: Entrada inválida. Por favor, digite apenas número inteiros para a idade.")
        
        while True:
            condicao = input("Digite a condição: ").strip().lower()
            if condicao in CONDICIONAIS:
                break
            elif condicao == "nenhuma":
                break
            print("Erro: Por favor, digite sua condicao correta (Exemplo: gestante, nenhuma, etc).")

        return [nome, idade, condicao]


def adicionarPacienteNasListas():

    pessoa = cadastrarPacientes()

    if pessoa[1] >= COND_IDADE or pessoa[2].lower() in CONDICIONAIS:
        paciente = Paciente(pessoa[0], pessoa[1], pessoa[2])
        fila_prioritaria.append(paciente)
        print(f"\nInfo: {pessoa[0]} entrou na fila prioritária.")
    else:
        paciente = Paciente(pessoa[0], pessoa[1], pessoa[2])
        fila_comum.append(paciente)
        print(f"\nInfo: {pessoa[0]} entrou na fila comum.")

def chamarProximoPaciente(fila_prioritaria, fila_comum):
    if fila_prioritaria:
        proximoPaciente = fila_prioritaria[0]
        print("Próximo(a) paciente é:")
        print(proximoPaciente.apresentar())
        fila_prioritaria.pop(0)
    elif fila_comum:
        proximoPaciente = fila_comum[0]
        print("Próximo(a) paciente é:")
        print(proximoPaciente.apresentar())
        fila_comum.pop(0)
    else:
        print("Não há mais pacientes!")

def mostrarPacientes():
    print("Fila de pacientes:\n")
    print("Prioritarios:")
    for i, pessoa in enumerate(fila_prioritaria, start=1):
        print(f"{i} - Nome: {pessoa.nome} | Idade: {pessoa.idade} | Condição: {pessoa.condicao} |")
    print("\nNão Prioritarios:")
    for i, pessoa in enumerate(fila_comum, start=len(fila_prioritaria)+1):
        print(f"{i} - Nome: {pessoa.nome} | Idade: {pessoa.idade} | Condição: {pessoa.condicao} |")    

def exibirMenu():
    while True:

        print("\n=====================================\n")
        print("Menu:\n1: Cadastrar\n2: Mostrar fila\n3: Proximo paciente\n0: Sair\n")
        comando = input("Digite o que deseja fazer: ")
        print("\n=====================================\n")

        if comando == "0":
            break
        elif comando == "1":
            adicionarPacienteNasListas()
        elif comando == "2":
            mostrarPacientes()
        elif comando == "3":
            chamarProximoPaciente(fila_prioritaria, fila_comum)
        else:
            print("Opção invalida. Tente novamente.")

exibirMenu()