lista = [10, 40, 20, 30]
maior = lista[0]

for i in lista:
    maior = max(maior, i)

print("O maior valor é:", maior)
