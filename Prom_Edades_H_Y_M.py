#Danya Natalie Lopez De la torre - 250254
#Calcula el promedio de edades de hombres y mujeres

#Solicita al usuario ingresar el numero de hombres y mujeres
hombres = int(input("Ingrese el numero de hombres: "))
mujeres = int(input("Ingrese el numero de mujeres: "))
#Inicializa las variables suma_hombres y suma_mujeres
suma_hombres = 0
suma_mujeres = 0
#Crea un ciclo que recorra los hombres
for i in range(hombres):
    #Solicita al usuario ingresar la edad del hombre
    edad_hombre = int(input(f"Ingrese la edad del hombre {i + 1}: "))
    #Suma la edad ingresada a la variable suma_hombres
    suma_hombres += edad_hombre
#Crea un ciclo que recorra las mujeres
for i in range(mujeres):
    #Solicita al usuario ingresar la edad de la mujer
    edad_mujer = int(input(f"Ingrese la edad de la mujer {i + 1}: "))
    #Suma la edad ingresada a la variable suma_mujeres
    suma_mujeres += edad_mujer
#Calcula el promedio de edades
promedio_hombres = suma_hombres / hombres if hombres > 0 else 0
promedio_mujeres = suma_mujeres / mujeres if mujeres > 0 else 0
#Imprime los resultados de los promedios
print(f"El promedio de edad de los hombres es {promedio_hombres}")
print(f"El promedio de edad de las mujeres es {promedio_mujeres}")
