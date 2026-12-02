nomes = ["Ana", "Tomas", "Roberto", "Carlos", "Sandro"]
procurar = input("Digite o nome a ser procurado: ")

for nome in nomes:
    if procurar == nome:
        print("Nome encontrado!")
        break
    else:
        print("Nome não encontrado!")


# nomes = ["Ana", "Tomas", "Roberto", "Carlos", "Sandro"]
# procurar = input("Digite o nome a ser procurado: ")
# encontrados = [nome for nome in nomes if procurar in nome]

# if encontrados:
#     print(f"Resultados encontrados: {', '.join(encontrados)}")
# else:
#     print("Nenhum nome encontrado.")


nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado:")

for nome in nomes:
    if procurar.upper() == nome.upper():
        print("Nome encontrado!")
        break
else:
    print("nome não encontrado!")
