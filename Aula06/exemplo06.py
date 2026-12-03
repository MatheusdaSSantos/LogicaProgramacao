frutas = ["morango", "tangerina", "abacaxi", "uva"]

# for tradicional
for i in range(len(frutas)):
    print(i, frutas[i])

# usando o enumerate
for i, fruta in enumerate(frutas):
    print(i, fruta)
