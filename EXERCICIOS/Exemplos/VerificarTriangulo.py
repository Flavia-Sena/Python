#Programa para verificar se é um triângulo válido pelos comprimentos dos seus lados
lado1 = float(input("Digite o comprimento do primeiro lado: ")) 
lado2 = float(input("Digite o comprimento do segundo lado: "))
lado3 = float(input("Digite o comprimento do terceiro lado: "))
if (lado1 < lado2 + lado3) and (lado2 < lado1 + lado3) and (lado3 < lado1 + lado2):
    print("Os lados formam um triângulo.")
else:
    print("Os lados não formam um triângulo.")
if lado1 == lado2 == lado3:
    print("O triângulo é equilátero.")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print("O triângulo é isósceles.")
else:
    print("O triângulo é escaleno.") 
