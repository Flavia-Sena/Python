#Calcular desconto de 10% em um produto em real
preco = float(input("Digite o preço do produto: R$ "))
desconto = preco * 0.10 
preco_final = preco - desconto
print("O preço final com desconto de 10% é: R$ {:.2f}".format(preco_final))
