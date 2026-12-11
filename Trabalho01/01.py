LINHAS = 10
COLUNAS = 12
PRECO_ASSENTO = 25.00
TOTAL_ASSENTOS = LINHAS * COLUNAS


VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
CIANO = "\033[96m"
NEGRITO = "\033[1m"
RESET = "\033[0m"

LARGURA = 50


def criar_sala():
    """CRIA A SALA COM TODOS OS ASSENTOS INICIALIZADOS COM 0 (LIVRE)."""
    return [[0 for _ in range(COLUNAS)] for _ in range(LINHAS)]


def moeda(valor):
    """FORMATA UM VALOR NO PADRAO BRASILEIRO: R$ 1.234,56"""
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def titulo(texto):
    print(f"{CIANO}{NEGRITO}╔{'═' * (LARGURA - 2)}╗")
    print(f"║{texto.upper().center(LARGURA - 2)}║")
    print(f"╚{'═' * (LARGURA - 2)}╝{RESET}")


def exibir_sala(sala):
    """LISTA TODOS OS ASSENTOS COM NUMERACAO DE LINHAS E COLUNAS."""
    print()
    print(f"{AMARELO}{NEGRITO}{'TELA'.center(LARGURA)}")
    print(f"{'▀' * LARGURA}{RESET}")
    print()

    cabecalho = "      " + "".join(f"{c:>3}" for c in range(COLUNAS))
    print(f"{NEGRITO}{cabecalho}{RESET}")
    print("      " + "───" * COLUNAS)

    for i, fila in enumerate(sala):
        celulas = ""
        for assento in fila:
            cor = VERMELHO if assento == 1 else VERDE
            celulas += f"{cor}{assento:>3}{RESET}"
        print(f"{NEGRITO}{i:>3}{RESET} │ {celulas}")

    print()
    print(f"  {VERDE}0 = LIVRE{RESET}     {VERMELHO}1 = OCUPADO{RESET}")
    print()


def ler_inteiro(mensagem):
    """LE UM NUMERO INTEIRO, REPETINDO SE O VALOR FOR INVALIDO."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print(f"{VERMELHO}VALOR INVALIDO! DIGITE UM NUMERO INTEIRO.{RESET}")


def exibir_resumo(reservados):
    livres = TOTAL_ASSENTOS - reservados
    perc_reservados = reservados / TOTAL_ASSENTOS * 100
    perc_livres = livres / TOTAL_ASSENTOS * 100
    total = reservados * PRECO_ASSENTO

    print()
    titulo("RESUMO FINAL")
    print()
    print(
        f"  {VERMELHO}ASSENTOS RESERVADOS ......: {reservados:>3}  ({perc_reservados:.2f}%){RESET}"
    )
    print(
        f"  {VERDE}ASSENTOS NAO RESERVADOS ..: {livres:>3}  ({perc_livres:.2f}%){RESET}"
    )
    print()
    print(f"  {AMARELO}{NEGRITO}TOTAL ARRECADADO .........: {moeda(total)}{RESET}")
    print()
    print(f"{CIANO}{'═' * LARGURA}{RESET}")
    print(f"{NEGRITO}{'OBRIGADO E ATE A PROXIMA SESSAO!'.center(LARGURA)}{RESET}")
    print(f"{CIANO}{'═' * LARGURA}{RESET}")


def main():
    sala = criar_sala()
    reservados = 0

    titulo("CINEMA - RESERVA DE ASSENTOS")
    print(f"  VALOR POR ASSENTO: {moeda(PRECO_ASSENTO)}")
    print("  PARA ENCERRAR, DIGITE UM VALOR NEGATIVO.")
    exibir_sala(sala)

    while True:
        print(f"{NEGRITO}DIGITE A LINHA E COLUNA DO ASSENTO:{RESET}")

        linha = ler_inteiro("  LINHA .: ")
        if linha < 0:
            break

        coluna = ler_inteiro("  COLUNA : ")
        if coluna < 0:
            break

        print()
        # CRITICA: ASSENTO INEXISTENTE
        if linha >= LINHAS or coluna >= COLUNAS:
            print(
                f"{VERMELHO}✘ ASSENTO NAO EXISTE! "
                f"LINHAS: 0 A {LINHAS - 1} | COLUNAS: 0 A {COLUNAS - 1}{RESET}"
            )
        # CRITICA: ASSENTO JA RESERVADO
        elif sala[linha][coluna] == 1:
            print(f"{VERMELHO}✘ ASSENTO JA ESTA RESERVADO{RESET}")
        else:
            sala[linha][coluna] = 1
            reservados += 1
            print(f"{VERDE}✔ ASSENTO RESERVADO COM SUCESSO !!{RESET}")

        exibir_sala(sala)

    exibir_resumo(reservados)


if __name__ == "__main__":
    main()
