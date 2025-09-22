print("Digite quantos segundos")
n = int(input())

h = int(n/3600)
m = int((n%3600)/60)
s = int(n%60)

print (n,"segundos são:",h,"horas,",m,"minutos e",s,"segundos.")