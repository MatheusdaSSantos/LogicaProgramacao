quantidade = 3
idades = []
maior = 0
menor = 0

for i in range(quantidade):
    idade = int(input("Digite uma idade: "))
    idades.append(idade)

for i in range(len(idades)):
    idade = idades[i]          
    if idade >= 18:
        maior += 1
    elif idade > 0:
        menor += 1
    else:
        print("Idade não aceita!")

print(f"São maiores de idades: {maior} pessoas.")
print(f"São menores de idades: {menor} pessoas.")