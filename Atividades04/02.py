"""2) Escreva um programa que remova todos os elementos ímpares de uma lista."""

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numeros = [n for n in numeros if n % 2 == 0]

print(numeros)
