matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
nova_coluna = [10, 20, 30]

for i in range(len(matriz)):
    matriz[i].append(nova_coluna[i])

print(matriz)
