#Desafio:Leia o nome completo de uma pessoa e exiba:
nome_completo = input("Digite seu nome completo: ")
print(nome_completo.upper())  # a) O nome em letras maiúsculas
print(nome_completo.split()[0])  # b) Apenas o primeiro nome
print(len(nome_completo.replace(" ", "")))  # c) A quantidade total de caracteres (sem contar espaços)