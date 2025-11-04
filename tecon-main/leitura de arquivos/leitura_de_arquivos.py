
# "r"  → Read (leitura) — erro se o arquivo não existir
# "w"  → Write (escrita) — cria novo arquivo (ou sobrescreve o existente)
# "x"  → Create (criar) — cria novo arquivo, mas ERRO se já existir
# "a"  → Append (acrescentar) — adiciona conteúdo ao final do arquivo
# "r+" → Leitura e escrita (sem apagar o conteúdo)
# "w+" → Escrita e leitura (apaga o conteúdo antes)
# "a+" → Acrescenta e permite leitura também


# Criar o arquivo (modo "w")
arquivo = open("nomes.txt", "w") #poderia usar x se fosse só para criar # cria ou sobrescreve o arquivo
arquivo.write("Amanda 03-05-2005\n")
arquivo.write("Rhuan 23-11-2001\n")
arquivo.close()  #fecha o arquivo

# Acrescentar novo nome (modo "a")
arquivo = open("nomes.txt", "a")  # abre para acrescentar sem apagar o que já existe
arquivo.write("Beatriz 09-09-2004\n")
arquivo.close()

# Ler o conteúdo do arquivo (modo "r")
arquivo = open("nomes.txt", "r")  # abre para leitura
nomes = arquivo.read()            # lê tudo como uma string
print("Conteúdo do arquivo:\n", nomes)
arquivo.close()

# Ler linha por linha dentro de uma lista
arquivo = open("nomes.txt", "r")
linhas = arquivo.readlines()      # cria uma lista com cada linha
print("Lista de nomes:", linhas)
arquivo.close()
