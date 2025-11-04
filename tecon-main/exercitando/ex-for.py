frutas = ["banana", "maçã", "uva", "laranja", "melancia"]

# 1. For com posição
print("\nFrutas com posição:")
for i in range(len(frutas)):
    print(f"{i+1} - {frutas[i]}")

# 2. For in (foreach)
print("\nFrutas com contagem de letras:")
for fruta in frutas:
    print(f"A fruta {fruta} tem {len(fruta)} letras.")

print()