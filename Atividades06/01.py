"""
1)Analise a tupla
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
Faça um programa que informe:
Quantidade de elementos:
Maior número:
Menor número:
Soma:
Média:
Quantidade de pares:
Quantidade de ímpares:
Quantidade de números maiores que 20:
Quantidade de números menores que 10:
"""

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

print(f"Quantidade de elementos: {len(numeros)}")
print(f"Maior número: {max(numeros)}")
print(f"Menor número: {min(numeros)}")
soma = sum(numeros)
print(f"Soma: {soma}")
print(f"Média: {soma / len(numeros)}")

pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]
maiores_que_20 = [n for n in numeros if n > 20]
menores_que_10 = [n for n in numeros if n < 10]

print(f"Quantidade de pares: {len(pares)}")
print(f"Quantidade de ímpares: {len(impares)}")
print(f"Quantidade de números maiores que 20: {len(maiores_que_20)}")
print(f"Quantidade de números menores que 10: {len(menores_que_10)}")
