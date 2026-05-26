#Resumo de linhas
#Receba várias linhas de texto numa única string (separadas por \n). Para cada linha, mostre linha N: X palavras (use split('\n') + split() por linha + enumerate).
texto = input("Digite várias linhas de texto (use \\n para separar): ")
linhas = texto.split("\n")
for i, linha in enumerate(linhas, start=1):
    palavras = linha.split()
    print(f"Linha {i}: {len(palavras)} palavras")
    for palavra in palavras:
        print(f"  - {palavra}")
    print()
