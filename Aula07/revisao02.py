paises = ['Brasil', 'Estados Unidos', 'China', 'chile', 'Bolívia']
pais = input("Insira o país que será removido da lista: ")

pais_encontrado = None
for p in paises:
    if p.lower() == pais.lower():
        pais_encontrado = p
        break

if pais_encontrado:
    paises.remove(pais_encontrado)
    print(f"Lista atualizada: {paises}")
else:
    print("País não encontrado na lista.")
