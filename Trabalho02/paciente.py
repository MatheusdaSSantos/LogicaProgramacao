from dados import total_quartos


def preencher_dados_paciente(pedir_especialidade=False):
    nome = input("Insira o nome do paciente: ").strip()
    while nome == "":
        print("O nome não pode estar vazio, por favor insira um nome!")
        nome = input("Insira o nome do paciente: ").strip()

    telefone = input("Insira o número de telefone do paciente: ").strip()
    while telefone == "":
        print("O número de telefone não pode estar vazio, por favor insira um número de telefone!")
        telefone = input("Insira o número de telefone do paciente: ").strip()

    data = input("Insira a data de nascimento: ").strip()
    while data == "":
        print("A data não pode estar vazia, por favor insira uma data!")
        data = input("Insira a data de nascimento: ").strip()

    paciente = {"nome": nome, "telefone": telefone, "data": data}

    if pedir_especialidade:
        especialidade = input("Insira a especialidade: ").strip()
        while especialidade == "":
            print("A especialidade não pode estar vazia, por favor insira uma especialidade!")
            especialidade = input("Insira a especialidade: ").strip()
        paciente["especialidade"] = especialidade

    return paciente


def validar_numero_quarto():
    while True:
        texto = input(f"Digite o número do quarto (1 a {total_quartos}): ").strip()
        if not texto.isdigit():
            print("Digite apenas números!")
        elif int(texto) < 1 or int(texto) > total_quartos:
            print("Quarto inexistente!")
        else:
            return int(texto)
