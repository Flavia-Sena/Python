import sqlite3

# Conexão com o banco
conexao = sqlite3.connect('loja.db')
cursor = conexao.cursor()

# --- SETUP: Preparação do Ambiente ---
cursor.executescript('''
    DROP TABLE IF EXISTS Matricula;
    DROP TABLE IF EXISTS Aluno;
    DROP TABLE IF EXISTS Curso;
    
    CREATE TABLE Aluno (id_aluno INTEGER PRIMARY KEY, nome TEXT, cidade TEXT);
    CREATE TABLE Curso (id_curso INTEGER PRIMARY KEY, nome_curso TEXT, carga_horaria INTEGER);
    CREATE TABLE Matricula (id_matricula INTEGER PRIMARY KEY, id_aluno INTEGER, id_curso INTEGER, data_matricula DATE);

    INSERT INTO Aluno VALUES (1, 'Maria', 'São Paulo'), (2, 'João', 'Rio'), (3, 'Pedro', 'São Paulo'), (4, 'Ana', 'Belo Horizonte');
    INSERT INTO Curso VALUES (10, 'Python', 40), (20, 'Java', 60), (30, 'Banco de Dados', 50);
    INSERT INTO Matricula VALUES (1, 1, 10, '2024-01-10'), (2, 1, 20, '2024-02-15'), (3, 2, 20, '2024-03-01'), (4, 3, 10, '2024-03-05');
''')

# Lista de Consultas (1 a 12)
consultas = [
    ("1. Nome do aluno e curso", "SELECT Aluno.nome, Curso.nome_curso FROM Aluno INNER JOIN Matricula ON Aluno.id_aluno = Matricula.id_aluno INNER JOIN Curso ON Matricula.id_curso = Curso.id_curso;"),
    ("2. Alunos e seus cursos (LEFT JOIN)", "SELECT Aluno.nome, Curso.nome_curso FROM Aluno LEFT JOIN Matricula ON Aluno.id_aluno = Matricula.id_aluno LEFT JOIN Curso ON Matricula.id_curso = Curso.id_curso;"),
    ("3. Cursos sem alunos", "SELECT Curso.nome_curso FROM Curso LEFT JOIN Matricula ON Curso.id_curso = Matricula.id_curso WHERE Matricula.id_matricula IS NULL;"),
    ("4. Qtd alunos por curso", "SELECT Curso.nome_curso, COUNT(Matricula.id_aluno) AS total_alunos FROM Curso LEFT JOIN Matricula ON Curso.id_curso = Matricula.id_curso GROUP BY Curso.nome_curso;"),
    ("5. Total de cursos por aluno", "SELECT Aluno.nome, COUNT(Matricula.id_curso) AS total_cursos FROM Aluno LEFT JOIN Matricula ON Aluno.id_aluno = Matricula.id_aluno GROUP BY Aluno.nome;"),
    ("6. Cursos com mais de 1 aluno", "SELECT Curso.nome_curso FROM Curso JOIN Matricula ON Curso.id_curso = Matricula.id_curso GROUP BY Curso.nome_curso HAVING COUNT(Matricula.id_aluno) > 1;"),
    ("7. Carga horária total por aluno", "SELECT Aluno.nome, SUM(Curso.carga_horaria) AS carga_total FROM Aluno JOIN Matricula ON Aluno.id_aluno = Matricula.id_aluno JOIN Curso ON Matricula.id_curso = Curso.id_curso GROUP BY Aluno.nome;"),
    ("8. Alunos no curso Java", "SELECT nome FROM Aluno WHERE id_aluno IN (SELECT id_aluno FROM Matricula WHERE id_curso = (SELECT id_curso FROM Curso WHERE nome_curso = 'Java'));"),
    ("9. Alunos sem matrícula", "SELECT nome FROM Aluno WHERE id_aluno NOT IN (SELECT id_aluno FROM Matricula);"),
    ("10. Curso maior carga horária", "SELECT nome_curso FROM Curso WHERE carga_horaria = (SELECT MAX(carga_horaria) FROM Curso);"),
    ("11. Alunos com mais cursos que a média", "SELECT Aluno.nome FROM Aluno JOIN Matricula ON Aluno.id_aluno = Matricula.id_aluno GROUP BY Aluno.id_aluno HAVING COUNT(Matricula.id_curso) > (SELECT AVG(contagem) FROM (SELECT COUNT(*) AS contagem FROM Matricula GROUP BY id_aluno));"),
    ("12. Aluno com maior nº de cursos", "SELECT Aluno.nome FROM Aluno JOIN Matricula ON Aluno.id_aluno = Matricula.id_aluno GROUP BY Aluno.id_aluno ORDER BY COUNT(Matricula.id_curso) DESC LIMIT 1;")
]

# Execução e exibição
print("--- RESULTADOS DA ATIVIDADE ---")
for titulo, sql in consultas:
    print(f"\n>>> {titulo}")
    cursor.execute(sql)
    for linha in cursor.fetchall():
        print(linha)

conexao.commit()
conexao.close()