Frutas = ["maça","banana","laranja","uva"]

#Imprimmir lista pelo indice
print(Frutas[-4])

#Alterando um elemento
Frutas[1]="Abacaxi"

print(Frutas)

#Adicionar um elemento
Frutas.append("Manga")
Frutas.insert(1,"Pêra")
Frutas.extend(["Kiwi","Melancia"])


#Removeelementos
Frutas.remove("laranja")
Frutas.pop()#Apaga o ultimo elemento
Frutas.pop(3)#Apaga pelo indice
Frutas.clear()#Apaga tudo
print(Frutas)

