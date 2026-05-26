#Crie um programa que calcule a nota de um aluno de acordo com o gabarito abaixo:
#gabarito[c,a,b,c,e,d,d,a,c,b] cada questão vale 1 ponto
gabarito = ['C','A','B','C','E','D','D','A','C','B']
respostas = []  
for i in range(10):
    resposta = input(f"Digite a resposta da questão {i+1}: ").upper()
    respostas.append(resposta)
#Calcular a nota
nota = 0
for i in range(10):
    if respostas[i] == gabarito[i]:
        nota = nota + 1
#Exiba a lista de respostas e o gabarito
print("Respostas do aluno:", respostas)
print("Gabarito:", gabarito)
print(f"A nota do aluno é: {nota}/10")
