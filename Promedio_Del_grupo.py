#Danya Natalie Lopez De la torre - 250254
#Obten el promedio de n alumnos

#Solicita al usuario ingresar el numero de alumnos
n = int(input("Ingrese el numero de alumnos: "))
#Inicializa la variable suma
suma = 0
#Crea un ciclo que recorra los alumnos
for i in range(n):
    #Solicita al usuario ingresar la calificacion del alumno
    calificacion = float(input(f"Ingrese la calificacion del alumno {i + 1}: "))
    #Suma la calificacion ingresada a la variable suma
    suma += calificacion
#Calcula el promedio
promedio = suma / n
#Imprime el resultado del promedio
print(f"El promedio de las calificaciones de los {n} alumnos es {promedio}")
