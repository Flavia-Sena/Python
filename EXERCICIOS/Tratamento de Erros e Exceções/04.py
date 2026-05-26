#Validação com rais
idade = int(input("Digite sua idade: "))
if idade < 0:
    raise ValueError("Idade não pode ser negativa.")
elif idade > 120:
    raise ValueError("Idade não pode ser maior que 120.")
print(f"Sua idade é: {idade}")
#a) Leia a idade do usuário
#b) Lance uma exceção ValueError com uma mensagem apropriada se a idade for inválida
