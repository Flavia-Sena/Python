#Contar ocorrências de uma palavra
#Dada uma frase e uma palavra-alvo,conte em qual indice (0-based) a palavra aparece(comparação case-insensitive).
frase = input("Digite uma frase: ").lower()
alvo = input("Digite a palavra a ser buscada: ").lower()
palavras = frase.split()
for i, palavra in enumerate(palavras):
    if palavra == alvo:
        print(i)
        break
else:
    print("Palavra não encontrada.")
    