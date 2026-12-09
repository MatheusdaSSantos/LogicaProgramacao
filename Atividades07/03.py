def converte(horas):
    if horas < 12:
        periodo = "A"
        if horas == 0:
            horas = 12
    else:
        periodo = "P"
        if horas > 12:
            horas -= 12
    return horas, periodo


def imprime(horas, minutos, periodo):
    print(f"{horas}:{minutos:02d} {periodo}.M.")


def main():
    repetir = "s"
    while repetir.lower() == "s":
        horas = int(input("Digite as horas: "))
        minutos = int(input("Digite as minutos: "))

        if horas < 0 or horas > 23 or minutos < 0 or minutos > 59:
            print("Horario invalido! ")
        else:
            horas12, periodo = converte(horas)
            imprime(horas12, minutos, periodo)

        repetir = input("Deseja continuar: ")


main()