#Peça uma frase e imprima cada palavra numerada a partir de 1  use enumereate(.., start=1).
frase = input("Digite uma frase: ")
palavras = frase.split()
for i, palavra in enumerate(palavras, start=1):
    print(i, palavra)