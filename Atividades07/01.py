def imprime_triangulo(n):
    for i in range(1, n + 1):
        print((str(i) + " ") * i)


n = int(input("Digite numero: "))
imprime_triangulo(n)