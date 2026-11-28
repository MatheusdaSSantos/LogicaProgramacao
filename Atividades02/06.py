"""Faça um programa para que leia a idade e o nome de um jogador de futebol.
Categorias:
De 10-17: categorias de base
18-40: profissional
acima de 40: master
abaixo de 10: escolinha
A resposta deverá ser conforme exemplo abaixo:
Entrada:
nome: João
idade: 30
Categoria: Profissional"""

nome = input("Digite seu nome: ")
idade = int(input("Insira sua idade: "))


match idade:
    case _ if idade >= 10 and idade <= 17:
        print(f"{nome}, você ficou na categoria de Base")
    case _ if idade >= 18 and idade <= 40:
        print(f"{nome}, você ficou na categoria Profissional")
    case _ if idade > 40 and idade < 120:
        print(f"{nome}, você ficou na categoria Master")
    case _ if idade < 10 and idade > 5:
        print(f"{nome}, você ficou na categoria Escolinha")
    case _ if idade <= 5 and idade > 0:
        print(f"{nome}, menores de 5 anos ainda não tem idade suficiente")
    case _ if idade <= 0 or idade >= 120:
        print(f"{nome}, você não inseriu uma idade válida")
