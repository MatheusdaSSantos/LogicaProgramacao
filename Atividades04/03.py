"""3)Ler uma lista de 10 números e mostre-os na ordem invertida."""

numeros = []

for i in range(10):
    n = float(input(f"Digite o {i + 1}º número: "))
    numeros.append(n)

numeros.reverse()

print("Números na ordem invertida:")
for n in numeros:
    print(n)
