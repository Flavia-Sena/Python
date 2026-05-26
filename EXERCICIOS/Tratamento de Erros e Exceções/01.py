#Divisão segura
try:
    num1 = int(input("Digite o primeiro número inteiro: "))
    num2 = int(input("Digite o segundo número inteiro: "))
    resultado = num1 / num2
    print(f"O resultado da divisão de {num1} por {num2} é: {resultado}")
except ValueError:
    print("Erro: Por favor, digite apenas números inteiros válidos.")
except ZeroDivisionError:
    print("Erro: Divisão por zero não é permitida.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")
#a) Leia dois números inteiros do usuário
#b) Exiba o resultado da divisão do primeiro pelo segundo
#c) Trate erros de entrada inválida e divisão por zero
