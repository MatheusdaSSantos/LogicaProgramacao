palavra = input("Digite uma palavra: ").lower()

vogais = "aeiouáéíóúâêîôûàãõ"
total = 0

for letra in palavra:
    if letra in vogais:
        total += 1

print(f'A palavra "{palavra}" possui {total} vogal(is).')
