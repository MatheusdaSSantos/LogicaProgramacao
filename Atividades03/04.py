texto = input("Digite uma palavra: ")

texto_limpo = texto.lower().replace(" ", "")

e_palindromo = True
tamanho = len(texto_limpo)

for i in range(tamanho // 2):
    if texto_limpo[i] != texto_limpo[tamanho - 1 - i]:
        e_palindromo = False
        break

if e_palindromo:
    print(f'"{texto}" é um palíndromo.')
else:
    print(f'"{texto}" Não é um palíndromo.')
