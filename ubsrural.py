# Projeto UBS Rural

# Classe e listas de filas (Deyvison e Henrique)
#  
# - classe com variáveis 'nome', 'idade', e 'condicao'
class Paciente:
    def __init__(self, nome, idade, condicao):
        self.nome = nome
        self.idade = idade
        self.condicao = condicao

    def apresentar(self):
        return f"Nome: {self.nome} - Idade: {self.idade} anos - Condição: {self.condicao}"

# - duas listas vazias, uma da fila prioritária e a outra fila comum
fila_prioritaria = []
fila_comum = []

# Lógica das funcionalidades (Felipe e Wesllen):

# - Função mandar paciente para a lista de espera com verificação 
#   se idade >= 60 ou condicao for gestante -> fila prioritária;
#   senão -> fila comum.
def adicionarPacienteNasListas():
    def cadastrarPacientes():
        print("Cadastro de pacientes:")
        while True:
            nome = input("digite o nome: ").strip().title()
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
            condicao = input("digite a condição: ").strip().lower()
            if condicao in ("gestante", "nenhum"):
                break
            print("Erro: Por favor, digite sua condicao correta (gestante ou nenhum)")

        return [nome, idade, condicao]

    pessoa = cadastrarPacientes()
    

    if pessoa[1] >= 60 or pessoa[2].lower() == "gestante":
        paciente = Paciente(pessoa[0], pessoa[1], pessoa[2])
        fila_prioritaria.append(paciente)
        print(f"{pessoa[0]} entrou na fila prioritária")
    else:
        paciente = Paciente(pessoa[0], pessoa[1], pessoa[2])
        fila_comum.append(paciente)
        print(f"{pessoa[0]} entrou na fila comum")
        
# - Função chamar pacientes na lista de prioridade primeiro, senão, chama fila comum. 
#   Se não tiver ninguém nas listas, não chama ninguém.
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


# Testes / simulação (Iago e Eduardo)
#
# - testar possiblidades de erro para soluções
def exibirMenu():
    while True:
        print("\nmenu de funcionalidades: ")
        print("1: cadastrar")
        print("2: mostrar fila")
        print("3: proximo paciente da fila")
        print("0: sair\n")
        comando = input("digite o que deseja fazer: ")
        print("\n")

        if comando == "0":
            break
        elif comando == "1":
            adicionarPacienteNasListas()
        elif comando == "2":
            print("Fila de pacientes:\n")
            print("Prioritarios:")
            for i, pessoa in enumerate(fila_prioritaria, start=1):
                print(f"{i} - Nome: {pessoa.nome}, Idade: {pessoa.idade}, Dondição: {pessoa.condicao}")
            print("\nNão Prioritarios:")
            for i, pessoa in enumerate(fila_comum, start=len(fila_prioritaria)+1):
                print(f"{i} - Nome: {pessoa.nome}, Idade: {pessoa.idade}, Condição: {pessoa.condicao}")
        elif comando == "3":
            chamarProximoPaciente(fila_prioritaria, fila_comum)
        else:
            print("opção invalida. tente novamente.")
exibirMenu()