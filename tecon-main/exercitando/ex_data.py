''' Desafio:
Peça ao usuário para digitar sua data de nascimento no formato DD/MM/AAAA.
O programa deve:
Calcular quantos anos a pessoa tem.
Exibir a data atual no formato "Terça-feira, 4 de Novembro de 2025".
Mostrar quantos dias faltam para o próximo aniversário.'''

from datetime import datetime

data_nascimento = input("Digite sua data de nascimento (DD/MM/AAAA): ")
# Converter string para data
data_nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")

hoje = datetime.now()

#  Calcular idade
idade = hoje.year - data_nascimento.year


# 5️Calcular dias para o próximo aniversário
proximo_aniversario = datetime(hoje.year, data_nascimento.month, data_nascimento.day)

if proximo_aniversario < hoje:
    proximo_aniversario = datetime(hoje.year + 1, data_nascimento.month, data_nascimento.day)
dias_para_aniversario = (proximo_aniversario - hoje).days

# Exibir data atual formatada
data_formatada = hoje.strftime("%A, %d de %B de %Y")

print(f"\n data a atual: {data_formatada}")
print(f"Você tem {idade} anos.")
print(f"Faltam {dias_para_aniversario} dias para o seu próximo aniversário.")
