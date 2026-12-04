"""1)Na lista abaixo retire os espaços e transforme em maiúsculo
produtos = ['Fogão',' Geladeira','Kindle','Som']"""

produtos = ['Fogão', ' Geladeira', 'Kindle', 'Som']

produtos = [p.replace(" ", "").upper() for p in produtos]

print(produtos)