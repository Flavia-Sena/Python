#TROCA DE VALORES ENTRE VARIÁVEIS
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
# Troca de valores
n1, n2 = n2, n1
print("Após a troca:")
print("Primeiro número:", n1)
print("Segundo número:", n2)
# Verificando se a troca foi bem-sucedida
if n1 != n2:
    print("Os valores foram trocados com sucesso!")
else:
    print("Os valores não foram trocados corretamente.")