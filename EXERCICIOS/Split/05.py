#Quebra por vírgula
#Receba uma string no formato"maça,banana,pera" e imprima os itens com indice (0-based) e valor.
frutas = input("Digite uma lista de frutas separadas por vírgula: ")
lista = frutas.split(",")
for i, fruta in enumerate(lista):
    print(i, fruta)
    