from datetime import datetime, date, timedelta 

agora = datetime.now()
print(agora)

doisDiasFuturos = agora + timedelta(days=2)
print(doisDiasFuturos)


dataAtual = date.today() #poderia ter usado o datatime.now e na hora de exibir no print usar o .date()
print(dataAtual)

