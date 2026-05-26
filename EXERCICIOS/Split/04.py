#Filtrar palavras curtas
#Dada uma frase, mostre as palavras com tamanho >= 4,numeradas.
frase = input("Digite uma frase: ")
palavras = frase.split()
for i, palavra in enumerate(palavras, start=1):
    if len(palavra) >= 4:
        print(i, palavra)
        