#Marcar palavras repetidas
#Dada uma frase, percorra as palavras e, se uma palavra já tiver aparecido antes (case-insensitive), acrescente "(repetida)" ao mostrar.
frase = input("Digite uma frase: ")
palavras = frase.split()
vistos = set()
for palavra in palavras:
    chave = palavra.lower()
    if chave in vistos:
        print(palavra, "(repetida)")
    else:
        print(palavra)
        vistos.add(chave)
        