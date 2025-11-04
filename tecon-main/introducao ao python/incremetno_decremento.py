#media 
 
nota1 = float(input("digite a primeira nota:"))
nota2 = float(input("digite a segunda nota:"))

media = nota1 + nota2 / 2

if media >=7 :
    print(f" media {media:.2f} voce foi aprovado")
else:
    print(f" media {media:.2f} voce foi reprovado")

idade = int(input("\nDigite sua idade: "))

# Encontrar a maior nota
maior_nota = max(nota1, nota2)

# Encontrar a menor nota
menor_nota = min(nota1, nota2)


print(f"Maior nota: {maior_nota}")
print(f"Menor nota: {menor_nota}")



# Incremento: soma 1
idade += 1
print(f"Ano que vem farei {idade} anos.")  # idade + 1

# Decremento: subtrai 1
idade -= 2  # subtrai 2 para voltar ao valor original e mostrar o anterior
print(f"Ano passado eu fiz {idade} anos.")  # idade - 1

# Multiplicação: multiplica o valor da variável
idade *= 2
print(f"Se eu tivesse o dobro da minha idade, teria {idade} anos!")  # idade * 2

# Divisão: divide o valor da variável
idade /= 2
print(f"Dividindo por 2, volto a ter {idade:.0f} anos.")  # idade / 2

# Módulo (opcional, pra exemplo extra)
idade %= 2
print(f"Se dividir minha idade por 2, o resto é {idade}.")