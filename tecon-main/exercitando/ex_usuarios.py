numeros = []  

for i in range(5):
    n = int(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

soma = sum(numeros)
media = soma / len(numeros)

print("\nOs números digitados foram:", numeros)
print("Soma =", soma)
print("Média =", media)
