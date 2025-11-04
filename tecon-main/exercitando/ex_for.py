
# 1. Cria pasta usuarios
if not os.path.exists("usuarios"):
    os.makedirs("usuarios")
    print("Pasta 'usuarios' criada!")

# 2. Coleta dados
nome_user = input("\nDigite o nome: ")
sobrenome_user = input("Digite o sobrenome: ")
data_nasc_user = input("Digite a data de nascimento (DD/MM/AAAA): ")

# 3. Calcula idade
nasc_user = datetime.strptime(data_nasc_user, "%d/%m/%Y")
idade_user = datetime.now().year - nasc_user.year
if (datetime.now().month, datetime.now().day) < (nasc_user.month, nasc_user.day):
    idade_user -= 1

# Cria arquivo do usuário
nome_arquivo = f"usuarios/{nome_user}.txt"
data_cadastro = datetime.now().strftime("%d/%m/%Y às %H:%M:%S")

with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Nome completo: {nome_user} {sobrenome_user}\n")
    arquivo.write(f"Data de nascimento: {data_nasc_user}\n")
    arquivo.write(f"Idade: {idade_user}\n")
    arquivo.write(f"Data de cadastro: {data_cadastro}\n")

print(f"\nUsuário {nome_user} cadastrado com sucesso!")

# 4. Lista todos os usuários
print("\n--- USUÁRIOS CADASTRADOS ---")
arquivos = os.listdir("usuarios")
for arq in arquivos:
    if arq.endswith(".txt"):
        nome_cadastrado = arq.replace(".txt", "")
        print(f"• {nome_cadastrado}")

# 5. Total de usuários
total = len([f for f in arquivos if f.endswith(".txt")])
print(f"\nTotal de usuários cadastrados: {total}")

print("\n" + "=" * 50)
print("TODOS OS EXERCÍCIOS CONCLUÍDOS! ")
print("=" * 50)