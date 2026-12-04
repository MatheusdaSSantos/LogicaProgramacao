"""5)Faça um programa que receba a temperatura média de cada mês do ano e armazene-as em uma lista. Em seguida,
calcule a média anual das temperaturas e mostre a média calculada juntamente com todas as temperaturas acima da média anual,
e em que mês elas ocorreram (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro, . . . ).
"""

meses = [
    "Janeiro",
    "Fevereiro",
    "Março",
    "Abril",
    "Maio",
    "Junho",
    "Julho",
    "Agosto",
    "Setembro",
    "Outubro",
    "Novembro",
    "Dezembro",
]

temperatura = []

for i in range(12):
    temp = float(input(f"temperatura média de {meses[i]}: "))
    temperatura.append(temp)

media_anual = sum(temperatura) / len(temperatura)

print(f"\n Média anual: {media_anual:.2f}ºC")
print("\nMeses com temperatura acima da média anual:")

for i in range(12):
    if temperatura[i] > media_anual:
        print(f"{i+1} - {meses[i]}: {temperatura[i]:.1f}ºC")
