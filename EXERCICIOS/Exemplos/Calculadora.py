#Imprimir uma tabuada
num =int(input("Digite um número para ver a tabuada: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num*i}")

#Somar os numeros ate o usuario digitar 0
soma = 0    
while n != 0:
    n = int(input("Digite um número (0 para sair): "))
    soma += n       
print("A soma dos números digitados é:", soma)

#Calcule o fatorial de um número
num = int(input("Digite um número para calcular o fatorial: "))
fatorial = 1
for i in range(i,num+1):
    fatorial *= i
print(f"O fatorial de {num} é {fatorial}")

