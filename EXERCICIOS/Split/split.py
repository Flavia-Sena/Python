frase = "Pyton é simples."
palavras = frase.split()
print(palavras)

frutas = "maça,banana,pera"
lista = frutas.split(",")
print(lista)

for i, fruta in enumerate(lista, start=1):
    print(i, fruta)