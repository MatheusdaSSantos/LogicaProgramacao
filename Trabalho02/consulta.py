from dados import (
    estado,
    valor_consulta_pediatria,
    valor_consulta_geral,
    especialidade_pediatria,
)
from paciente import preencher_dados_paciente


def consulta_ambulatorial():
    paciente = preencher_dados_paciente(pedir_especialidade=True)

    if paciente["especialidade"].lower() == especialidade_pediatria:
        valor = valor_consulta_pediatria
    else:
        valor = valor_consulta_geral

    estado["total_consultas"] += 1
    estado["pessoas_consultadas"] += 1
    estado["valor_consultas"] += valor

    print(f"Consulta cadastrada! Valor: R$ {valor:.2f}")
