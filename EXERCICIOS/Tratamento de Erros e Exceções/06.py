#Uso de finally
try:
    numero = int(input("Digite um número inteiro: "))
    dobro = numero * 2
    print(f"O dobro de {numero} é {dobro}.")
except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")
finally:
    print("Programa finalizado.")
#a) Leia um número inteiro
#b) Exiba seu dobro
#c) Independentemente de erro ou sucesso, exiba a mensagem: Programa finalizado.
