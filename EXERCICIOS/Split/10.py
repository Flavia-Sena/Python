#Quebrar caminho de arquivo
#Dada "C:/Users/Alfredo/Documents/aula.txt", separe pelos '/' e liste cada segmento com seu índice.
caminho = "C:/Users/Alfredo/Documents/aula.txt"
partes = caminho.split("/")
for i, parte in enumerate(partes):
    print(i, parte)
    