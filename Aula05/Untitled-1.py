senha = ""
senha_correta = "123"
tentativas = 3

while tentativas >= 0:
    senha = input("Digite a senha: ")
    if senha != senha_correta and tentativas > 0:
        print(f"Você tem mais {tentativas}")
        tentativas -= 1
    elif tentativas == 0:
        print("Acesso bloqueado!")
        break
    elif senha == senha_correta:
        print("Acesso permitído!")
        break