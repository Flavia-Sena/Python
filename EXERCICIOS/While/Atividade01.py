#Contador Regressivo 
n = int(input("Digite um número para iniciar a contagem regressiva: "))
while n >= 0:
    print(n)
    n -= 1
print("LANÇAMENTO!")


#Soma de lista(for com coleção)
numeros = [1, 2, 3, 4, 5]
soma = 0
for numero in numeros:
    soma += numero
print(f"A soma dos números é: {soma}")