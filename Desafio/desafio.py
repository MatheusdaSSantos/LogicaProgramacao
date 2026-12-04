voto_x = 0
voto_y = 0
voto_bco = 0

print("SISTEMA DE VOTAÇÃO")

while True:
    voto = int(input("Digite seu voto: "))
    if voto ==1:
        voto_x += 1
        print("Você votou no candidato X!")
        print(">>> Para encerrar a votação digite: 0")
    elif voto ==2:
        voto_y += 1
        print("Você votou no candidato Y!")
        print("Para encerrar a votação digite: 0")
    elif voto ==3:
        voto_bco += 1
        print("Você votou em branco!")
        print("Para encerrar a votação digite: 0")
    elif voto ==0:
        print("Votação encerrada!")
        break
    else:
        print("Voto Nulo!")
        print("Para encerrar a votação digite: 0")

num_votos = (voto_x + voto_y + voto_bco)
px = ((voto_x / num_votos)*100)
py = ((voto_y / num_votos)*100)
pb = ((voto_bco / num_votos)*100)

print(f"Votos candidato X: {voto_x} com {px:.2f}% dos votos")
print(f"Votos candidato Y: {voto_y} com {py:.2f}% dos votos")
print(f"Votos em Branco: {voto_bco} com {pb:.2f}% dos votos")

if px > py:
    print("Candidato X eleito!")
else:
    print("Candidato Y eleito!")