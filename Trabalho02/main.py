from consulta import consulta_ambulatorial
from internacao import internacao, alta_hospitalar
from quartos import listar_quartos
from faturamento import faturamento


def exibir_menu():
    print("=" * 40)
    print(" HOSPITAL XPTO")
    print("=" * 40)
    print("1 - Consulta Ambulatorial")
    print("2 - Internação")
    print("3 - Alta Hospitalar")
    print("4 - Listar Quartos")
    print("5 - Faturamento")
    print("6 - Sair do Programa")
    print("=" * 40)


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            consulta_ambulatorial()
        elif opcao == "2":
            internacao()
        elif opcao == "3":
            alta_hospitalar()
        elif opcao == "4":
            listar_quartos()
        elif opcao == "5":
            faturamento()
        elif opcao == "6":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida! Digite um número de 1 a 6.")


if __name__ == "__main__":
    main()
