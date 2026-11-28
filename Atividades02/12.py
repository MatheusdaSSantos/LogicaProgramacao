'''Criar um algoritmo para ler dois números do tipo inteiro e mostrar se um é multiplo do outro em qualquer ordem de digitação.'''

num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))

if num1 == 0 or num2 == 0:
    print("Não é possível verificnum1r: divisão por zero.")
elif num1 % num2 == 0:
    print(f"{num1} é múltiplo de {num2}.")
elif num2 % num1 == 0:
    print(f"{num2} é múltiplo de {num1}.")
else:
    print("Nenhum dos números é múltiplo do outro.")