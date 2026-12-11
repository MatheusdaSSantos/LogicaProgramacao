joao = {"Maria", "Pedro", "Lucas", "Julia"}
marina = {"Pedro", "Julia", "Amanda", "Carlos"}

# Quem são as pessoas em comum que eles seguem
print(joao.intersection(marina))
print(joao & marina)

# quem apenas Marina segue e João não?
print(marina - joao)

# Quantas pessoas diferentes são seguidas pelos dois? 6
print(len(joao | marina))
