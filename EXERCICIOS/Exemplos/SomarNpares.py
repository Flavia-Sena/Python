#Somar os números pares de 1 á 50
s = 0
for i in range(1, 51):
    if i % 2 == 0:
        print("Número par encontrado:", i)
        s += i
print("A soma dos números pares de 1 a 50 é:", s)