#Primeira letra de cada palavra
#Dada uma frase,exiba a posição (1-based) e a primeira letra de cada palavra.
frase = input("Digite uma frase: ")
palavras = frase.split()    
for i, palavra in enumerate(palavras, start=1):
    print(i, palavra[0])