idade = int(input("Qual a sua idade? "))
possui_habilitacao = input("Você já possui habilitação? (s/n) ").strip().lower() == "s"

mensagem = (
    "Você ainda não pode ter habilitação."
    if idade < 18
    else (
        "Você já tem habilitação."
        if possui_habilitacao
        else "Você já tem idade para tirar a habilitação."
    )
)
print(mensagem)
