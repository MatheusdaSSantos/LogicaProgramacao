"""4)Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média."""

notas = []
quantidade = 4
soma = 0

while len(notas) < quantidade:
    nota = float(input("Digite suas notas: "))
    notas.append(nota)

media = sum(notas) / len(notas)
print(media)
