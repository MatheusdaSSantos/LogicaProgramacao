nome = input("Nome do cliente: ")
saldo = float(input("Digite o saldo do cliente: "))
saque = float(input("Digite o valor do saque: "))

if saque <= 0:
    print("Valor do saque inválido!")
elif saque > saldo:
    print("Saldo insuficiente para realizar o saque!")
else:
    saldo -= saque
    print(
        f"Saque realizado com sucesso.\nO saldo atual do cliente {nome} é R$ {saldo:.2f}."
    )
