#CSV simples para tabela
#Dada uma string "nome,idade,cidade\nAna;23;Recife\nJoão;31;Maceió", separe linhas com split("\n") e depois colunas com split(";") e mostre cada célula numerada por linha/coluna.
csv = "nome,idade,cidade\nAna;23;Recife\nJoão;31;Maceió"
linhas = csv.split("\n")
print(linhas)

for i, linha in enumerate(linhas, start=1):
    colunas = linha.split(";")
    for j, coluna in enumerate(colunas, start=1):
        print(f"{i},{j} - {coluna}")