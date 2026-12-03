paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

while True:
    pais = input("Digite o nome do país: ")
    
    if pais in paises:
        print("O país está na lista!")
        break
    else:
        print("O país não está na lista. Tente novamente.")
