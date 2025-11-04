'''Desafio:
Crie um programa que:
Verifique se existe uma pasta chamada relatorios.
Caso não exista, crie-a.
Dentro dela, gere um arquivo log.txt com o conteúdo:'''

import os

# Verifica se pasta existe
if not os.path.exists("relatorios"):
    os.makedirs("relatorios")
    print("Pasta 'relatorios' criada!")
else:
    print("Pasta 'relatorios' já existe!")

# Cria arquivo log.txt
agora = datetime.now().strftime("%d/%m/%Y às %H:%M:%S")
with open("relatorios/log.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Arquivo criado com sucesso em: {agora}\n")

print("Arquivo 'log.txt' criado com sucesso!\n")