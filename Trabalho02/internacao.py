from dados import estado, valor_internacao
from paciente import preencher_dados_paciente, validar_numero_quarto
from quartos import verificar_quarto_disponivel, listar_vagas


def internacao():
    listar_vagas()
    numero = validar_numero_quarto()

    if verificar_quarto_disponivel(numero):
        paciente = preencher_dados_paciente()
        estado["quartos"][numero - 1] = True
        estado["pacientes_quartos"][numero] = paciente
        estado["total_internacoes"] += 1
        estado["internados_atualmente"] += 1
        estado["valor_internacoes"] += valor_internacao
        print("Quarto reservado com sucesso!")
    else:
        print("Quarto Ocupado!")


def alta_hospitalar():
    numero = validar_numero_quarto()

    if verificar_quarto_disponivel(numero):
        print("Este quarto já está desocupado!")
    else:
        paciente = estado["pacientes_quartos"].pop(numero)
        estado["quartos"][numero - 1] = False
        estado["internados_atualmente"] -= 1
        # total_internacoes NÃO diminui
        print(f"Alta realizada para {paciente['nome']}. Quarto {numero} liberado.")
