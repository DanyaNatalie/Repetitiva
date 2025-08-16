#Danya Natalie Lopez De la torre - 250254
#Calcula si un corredor es apto para una categoria

#Solicita al usuario ingresar la el tiempo del corredor en minutos para los 10 dias
tiempos = []
for i in range(1, 11):
    tiempo = float(input(f"Ingrese el tiempo del dia {i} en minutos: "))
    tiempos.append(tiempo)
#Calcula el promedio de los tiempos
promedio = sum(tiempos) / len(tiempos)
#Determina la categoria del corredor
if promedio <= 15:
    categoria = "Apto"
else:
    categoria = "No Apto"
    
