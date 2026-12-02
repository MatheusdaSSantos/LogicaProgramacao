'''Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo usuário 
e diga no final quantos são de maior e menor idade.'''

quantidade = int(input("Quantas pessoas deseja informar? "))

maiores = 0
menores = 0

for i in range(1, quantidade + 1):
    idade = int(input(f"Digite a idade da pessoa {i}: "))
    if idade >= 18:
        maiores += 1
    else:
        menores += 1

print(f"\nMaiores de idade: {maiores}")
print(f"Menores de idade: {menores}")
