# Declarar variáveis fixas
nome = "Amanda"
idade = 20
altura = 1.64

print(nome, idade, altura)

# Pedir pro usuário declarar
nome1 = str(input("Digite seu nome: "))
idade1 = int(input("Digite sua idade: "))
altura1 = float(input("Digite sua altura: "))

# Criar uma variável booleana
maior_de_idade = idade1 >= 18  # vai guardar True ou False

# Exibir os dados com f-string
print(f"\nOlá, {nome1}! Você tem {idade1} anos e mede {altura1}m.")
print(f"É maior de idade? {maior_de_idade}")
