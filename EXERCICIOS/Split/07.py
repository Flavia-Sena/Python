#Remover palavras vazias
#Dada uma frase com multiplos espaços,separe as palavras ignorando vazios e mostre-as numeradas(dica: split()sem argumento já trata multiplos espaços).
frase = "  Python   é   simples.  "
palavras = frase.split()
for i, palavra in enumerate(palavras, start=1):
    print(i, palavra)
