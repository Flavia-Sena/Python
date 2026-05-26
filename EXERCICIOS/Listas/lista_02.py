numeros = [0,1,2,3,4,5,6]
print(numeros)

#fatiamento de numeros
print(numeros[2:5])
print(numeros[:4])
print(numeros[3:])

#Funções
#Tamanho da lista
print(len(numeros))

#Valor máximo
print("maximo:",max(numeros))
#Valor Mínimo
print("minimo:",min(numeros))
#soma
print("soma=",sum(numeros))

#Inverte a ordem da lista
numeros.reverse()
print("lista reserva:",numeros)

#Ordem crescente
numeros.sort()
print("ordem crescente:",numeros)

#Ordem decrescente
numeros.sort(reverse=True)
print("Ordem decrescente:",numeros)

#PERCAORRER A LISTA
for n in numeros:
    print("O número é:",n)

for indice, num in enumerate(numeros):
    print(f"Posição {indice}:{num}")