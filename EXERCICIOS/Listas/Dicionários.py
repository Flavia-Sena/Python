#Mapeia chaves unicas para valores associados
aluno = {"nome": "João", "idade": 20, "curso": "Engenharia"}
aluno["nota"] = 8.5  # Adiciona novo par
aluno["idade"] = 21  # Atualiza valor existente
print(aluno["nome"])  # Acessa valor pela chave
print(aluno.keys())  # Exibe todas as chaves  

#Tuplas são imutáveis
ponto = (10, 20)
print(ponto[0])  # Acessa elemento da tupla  

#Lista de tuplas
pessoas = ["Ana",30,"São Paulo"], ["Bruno",25,"Rio de Janeiro "], ["Carla",28,"Belo Horizonte"]
for nome, idade, cidade in pessoas:
    print(f"Nome: {nome}, Idade: {idade}, Cidade: {cidade}")

