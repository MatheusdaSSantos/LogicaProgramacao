def operacoes(a, b):
    return a + b, a - b, a * b, a / b


soma, sub, mult, div = operacoes(10, 2)
print(f"Soma: {soma}")
print(f"Subtração: {sub}")
print(f"Multipllicação: {mult}")
print(f"Divisão: {div}")


def operacoes2(a, b):
    return {"soma": a + b, "subtracao": a - b, "multiplicacao": a * b, "divisao": a / b}


resultados = operacoes2(10, 2)
print(f"Resultado: {resultados['subtracao']}")


def operacoes3(a, b):
    return [a + b, a - b, a * b, a / b]


div = operacoes3(10, 2)
print(f"Divisão: {div[3]}")
