def soma(a, b):
    return a + b


resultado = soma(20, 40)
print(resultado)
print(soma(10, 30))
print(f"Resultado: {soma(30, 50)}")


def cadastro(nome: str, idade: int):
    print(nome, idade)


cadastro(idade=20, nome="Matheus")


def saudar(nome="Visitante"):
    print(nome)


saudar()
saudar("Matheus")
