#Tratamento de múltiplas exceções
try:
    valor1 = int(input("Digite o primeiro valor inteiro: "))
    valor2 = int(input("Digite o segundo valor inteiro: "))
    soma = valor1 + valor2
    print(f"A soma de {valor1} e {valor2} é: {soma}")
except ValueError:
    print("Erro: Por favor, digite apenas números inteiros válidos.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")
#a) Leia dois valores do usuário
#b) Tente somá-los como inteiros
#c) Trate erros de entrada inválida e outros erros inesperados
