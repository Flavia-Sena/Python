#Leia 5 números e exiba o maior e o menor valor 
numeros = []
for i in range(5):
    num = int(input("Digite um número: "))
    numeros.append(num)#Adiciona o número à lista
print("Maior número:", max(numeros))
print("Menor número:", min(numeros))  

