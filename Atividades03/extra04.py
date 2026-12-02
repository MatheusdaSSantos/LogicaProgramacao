palavra = input("Digite uma palavra: ")
baixa = palavra.lower().replace(" ", "").replace(",", "").replace("-", "")
tamanho = len(baixa)
invertida = ""

for i in range(tamanho, 0, -1):
    invertida += baixa[i-1].lower().replace(" ", "").replace(",", "").replace("-", "")

if baixa == invertida:
    print(f"Palavra incial: {baixa}")
    print(f"A palavra {invertida} é palindroma!")
else:
    print(f"Palavra incial: {baixa}")
    print(f"A palavra {invertida} não é palindroma!")