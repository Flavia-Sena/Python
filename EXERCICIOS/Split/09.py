#Extrair dominios de emails 
#Receba uma string com e-mails separados por espaço. Para cada e-mail, pegue o que vem depois de '@' e exiba numerado.
emails = input("Digite uma lista de e-mails separados por espaço: ")
lista = emails.split()
for i, email in enumerate(lista, start=1):
    dominio = email.split("@")[-1]
    print(i, dominio)
    