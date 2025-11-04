# Use if + elif + else quando apenas UMA condição deve ser executada.
# Use vários if separados quando MAIS DE UMA condição pode ser verdadeira.

usuario = str(input("digite o seu nome: "))
senha = int(input("digite a sua senha: "))

if usuario == "amanda" or senha == 1234:
    print( "acesso permitido")
else:
    print('acesso negado')

## dias da semana 
dia = int(input("Digite um número de 1 a 7: "))

if dia == 1:
    print("Hoje é segunda-feira!")
elif dia == 2:
    print("Hoje é terça-feira!")
elif dia == 3:
    print("Hoje é quarta-feira!")
elif dia == 4:
    print("Hoje é quinta-feira!")
elif dia == 5:
    print("Hoje é sexta-feira!")
elif dia == 6:
    print("Hoje é sábado!")
elif dia == 7:
    print("Hoje é domingo!")
else:
    print("Número inválido! Digite um valor entre 1 e 7.")
