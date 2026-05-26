#Acesso a lista Considere a lista:
numeros = [10, 20, 30, 40]
try:
    indice = int(input("Digite um índice (0 a 3): "))
    print(f"O valor no índice {indice} é: {numeros[indice]}")
except IndexError:
    print("Erro: Índice inválido. Por favor, digite um índice entre 0 e 3.")
except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")
#a) Considere a lista: numeros = [10, 20, 30, 40]
#b) Solicite um índice ao usuário e exiba o valor correspondente    
#c) Trate o erro caso o índice seja inválido
