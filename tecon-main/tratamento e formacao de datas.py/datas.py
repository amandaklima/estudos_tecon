from datetime import datetime, timedelta, date, time
from zoneinfo import ZoneInfo  # Para fuso horário (Python 3.9+)

# timedelta serve para fazer operações com datas e horas (adiantar, atrasar, diferença)

# datetime: trabalha com data e hora completas
# date: trabalha só com data (ano, mês, dia)
# time: trabalha só com hora (hora, minuto, segundo)

# Boa prática: No terminal, instale tzdata para obter fuso horário corretamente de qualquer lugar
# pip install tzdata

# timestamp: número de segundos desde 1 de janeiro de 1970 (epoch)
timestamp_atual = datetime.now().timestamp()
print("Timestamp atual:", timestamp_atual)

# Obter data e hora atual
hoje = datetime.now()
print("Hoje:", hoje)

# Acessar partes da data
print("Dia:", hoje.day)
print("Mês:", hoje.month)
print("Ano:", hoje.year)

# Acessar partes da hora
print("Hora:", hoje.hour)
print("Minuto:", hoje.minute)
print("Segundo:", hoje.second)

# Alterar uma informação da data usando replace
data_alterada = datetime(2025, 11, 5, 18)
data_alterada = data_alterada.replace(year=2015)
print("Data alterada:", data_alterada)

# Calcular tempo restante até uma data
data_formatura = datetime(2025, 11, 5, 18)
resta = data_formatura - hoje
print("Tempo restante até a formatura:", resta)

# Converter string para datetime
data_contratacao_str = "20/11/2025"
data_contratacao = datetime.strptime(data_contratacao_str, "%d/%m/%Y")
print("Data de contratação:", data_contratacao)

# Formatar data em string
print("Data formatada (dd/mm/aaaa):", hoje.strftime("%d/%m/%Y"))
print("Dia da semana:", hoje.strftime("%A"))

# Trabalhando com fuso horário
# Exemplo: horário de Brasília (UTC-3)
horario_brasilia = hoje.astimezone(ZoneInfo("America/Sao_Paulo"))
print("Horário de Brasília:", horario_brasilia)

# Exemplo: fuso horário de Nova York
horario_ny = hoje.astimezone(ZoneInfo("America/New_York"))
print("Horário de Nova York:", horario_ny)

# Exemplo de uso de timedelta para adicionar ou subtrair tempo
amanha = hoje + timedelta(days=1)
print("Amanhã:", amanha)

hora_atras = hoje - timedelta(hours=4)
print("4 horas atrás:", hora_atras)

