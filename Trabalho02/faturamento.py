import pandas as pd
from dados import estado


def faturamento():
    num_consultas = estado["total_consultas"]
    num_internacoes = estado["total_internacoes"]
    total_consultas = estado["valor_consultas"]
    total_internacoes = estado["valor_internacoes"]
    total_geral = total_consultas + total_internacoes

    tabela = pd.DataFrame({
        "Item": ["Consultas", "Internações", "Total geral"],
        "Quantidade": [num_consultas, num_internacoes, num_consultas + num_internacoes],
        "Valor": [f"R$ {total_consultas:.2f}",
                  f"R$ {total_internacoes:.2f}",
                  f"R$ {total_geral:.2f}"],
    })

    print("\nFaturamento total:\n")
    print(tabela.to_string(index=False))
    print()