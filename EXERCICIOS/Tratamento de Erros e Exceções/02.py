#Conversão de tipo Solicite ao usuário que digite um número inteiro.
try:
    numero = int(input("Digite um número inteiro: "))
    print(f"Você digitou o número: {numero}")
except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")
#a) Leia a entrada do usuário
#b) Converta a entrada para um número inteiro
#c) Trate o erro caso a conversão falhe
