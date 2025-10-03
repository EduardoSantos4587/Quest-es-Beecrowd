segundos = int(input())
minutos = 0
horas = 0

while(segundos >= 60):
    segundos= segundos-60
    minutos = minutos+1
while(minutos >= 60):
    minutos = minutos - 60
    horas = horas+1
print(f"{horas}:{minutos}:{segundos}")