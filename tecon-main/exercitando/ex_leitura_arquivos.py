# Primeiro cria o arquivo nomes.txt
with open("nomes.txt", "w", encoding="utf-8") as f:
    f.write("Amanda\nRhuan\nKiara\nPedro\n")

# Lê o arquivo
with open("nomes.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

print("Nomes encontrados:")
for nome in linhas:
    print(nome.strip().capitalize())

print(f"\nTotal de linhas: {len(linhas)}\n")