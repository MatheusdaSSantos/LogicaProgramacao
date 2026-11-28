'''A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. Cada pãozinho custa R$ 0,50 e a broa custa
R$ 5,00. Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto deve guardar numa conta de poupança
(10% do total arrecadado). Você foi contratado para fazer os cálculos para o dono. Com base nestes fatos, faça um algoritmo para ler as quantidades de
pães e de broas, e depois calcular os dados solicitados.'''

paes = int(input("Quantidade de pães franceses vendidos: "))
broas = int(input("Quantidade de broas vendidas: "))

total_paes = paes * 0.50
total_broas = broas * 5.00
total_arrecadado = total_paes + total_broas

poupanca = total_arrecadado * 0.10

print(f"Total arrecadado: R$ {total_arrecadado:.2f}")
print(f"Valor a guardar na poupança: R$ {poupanca:.2f}")