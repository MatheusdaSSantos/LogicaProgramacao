peso = float(input("Digite o peso em kg: ").replace(",", "."))
altura = float(input("Digite a altura em metros: ").replace(",", "."))

imc = peso / (altura**2)

print(f"IMC: {imc:.2f}")

if imc < 18.5:
    print("Classificação: Abaixo do peso normal")
elif imc < 25:
    print("Classificação: Peso normal")
elif imc < 30:
    print("Classificação: Excesso de peso")
elif imc < 35:
    print("Classificação: Obesidade classe I")
elif imc < 40:
    print("Classificação: Obesidade classe II")
else:
    print("Classificação: Obesidade classe III")
