#Exceção personalizada simples
try:
    numero = int(input("Digite um número inteiro: "))
    if numero == 0:
        raise Exception("Número zero não é permitido.")
    print(f"Você digitou o número: {numero}")
except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")
except Exception as e:
    print(f"Exceção personalizada: {e}")
#a) Leia um número inteiro
#b) Caso o número seja zero, lance manualmente uma exceção com a mensagem:
#   Número zero não é permitido.