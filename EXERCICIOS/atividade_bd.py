import sqlite3

# Preparação do Ambiente
conexao = sqlite3.connect('loja.db')
cursor = conexao.cursor()

# Modelagem da Tabela 
cursor.execute('''
    CREATE TABLE IF NOT EXISTS produto (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL,
        estoque INTEGER
    )
''')

# Inserção de Dados (Versão Segura)
# Utilizamos parâmetros (?) para prevenir SQL Injection
print("\n--- Cadastro de Produto ---")
nome = input("Nome do produto: ")
preco = float(input("Preço: "))
estoque = int(input("Estoque: "))

dados = (nome, preco, estoque)
cursor.execute("INSERT INTO produto (nome, preco, estoque) VALUES (?, ?, ?)", dados)

# Inserção INSEGURA (Experimento de SQL Injection)
# [Atenção]: Descomentar apenas para o teste de invasão
#nome_inseguro = input("Nome do produto: ")
#preco_inseguro = input("Preço: ")
#estoque_inseguro = input("Estoque: ")
#sql = f"INSERT INTO produto (nome, preco, estoque) VALUES ('{nome_inseguro}', {preco_inseguro}, {estoque_inseguro})"
#cursor.execute(sql) 

# Consultas Simples: Listar todos os produtos
print("\n--- Todos os Produtos Cadastrados ---")
cursor.execute("SELECT * FROM produto")
produtos = cursor.fetchall()
for id_prod, nome_prod, preco_prod, estoque_prod in produtos:
    print(f"ID: {id_prod} | Nome: {nome_prod} | Preço: R$ {preco_prod:.2f} | Estoque: {estoque_prod}")

# Filtro: produtos com estoque > 10
print("\n--- Produtos com Estoque Superior a 10 ---")
cursor.execute("SELECT * FROM produto WHERE estoque > 10")
produtos_filtrados = cursor.fetchall()
for id_prod, nome_prod, preco_prod, estoque_prod in produtos_filtrados:
    print(f"ID: {id_prod} | Nome: {nome_prod} | Preço: R$ {preco_prod:.2f} | Estoque: {estoque_prod}")

# Gravando alterações e fechando conexão
conexao.commit()
conexao.close()
print("\nOperação finalizada com sucesso.")
