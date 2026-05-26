#Inverter pares (índice, palavra)
#Dada uma frase, crie uma lista de tuplas (palavra, índice) e mostre o resultado.
frase = "Invertendo indice palavra"
pares =[(p,i)for i,p in enumerate(frase.split())]
print(pares)

for palavra, indice in pares:
    print(indice, palavra)
