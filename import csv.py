import csv

# your archive .csv
arquivo = "";

nomes = []

with open(arquivo, newline='', encoding="utf-8") as csvfile:
    leitor = csv.reader(csvfile)
    next(leitor)
    for linha in leitor:
        nome = linha[1]
        nomes.append(nome)

for n in nomes:
    print(n)
