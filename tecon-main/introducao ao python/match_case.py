item = input("Digite o que deseja comprar (caneta, caderno, borracha, lápis): ").lower() # .lowe serve para deixar tudo minusculo

match item:
    case "caneta":
        print("Caneta custa R$ 2,50")
    case "caderno":
        print("Caderno custa R$ 15,00")
    case "borracha":
        print("Borracha custa R$ 1,20")
    case "lápis" | "lapis":
        print("Lápis custa R$ 1,00")
    case _:
        print("Desculpe, esse item não está disponível.")
