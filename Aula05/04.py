senha_correta = "123"
max_tentativas = 3

for tentativa in range(1, max_tentativas + 1):
    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso liberado!")
        break

    print(f"Senha incorreta ({tentativa}/{max_tentativas}).")
else:
    print("Número máximo de tentativas atingido. Encerrando...")
    raise SystemExit

print("Bem-vindo ao sistema!")