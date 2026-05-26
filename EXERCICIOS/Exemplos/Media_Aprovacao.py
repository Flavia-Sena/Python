#MÉDIA E APROVAÇÃO
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))
media = (n1 + n2 + n3) / 3
if media >= 7:
    print("A média é:", media, "- Aluno aprovado!")
else:
    print("A média é:", media, "- Aluno reprovado!")

#Condiçaõ Encadeada, media escolar
media = float(input("Digite a sua média escolar: "))
if media >= 7:
    print("Aprovado")   
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")