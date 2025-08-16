#Danya Natalie Lopez De la torre - 250254
#Encontrar el numero mayor de n numeros

#Solicita al usuario ingresar la cantidad de numeros
n = int(input("Ingrese la cantidad de numeros para encontrar el mayor: "))
#Inicializa la variable mayor con un valor bajo
mayor = float('-inf')
#Crea un ciclo que recorra los numeros desde 1 hasta N
for i in range(n):
    #Solicita al usuario ingresar un numero
    numero = float(input(f"Ingrese el numero {i + 1}: "))
    #Si el numero ingresado es mayor que el actual mayor, lo actualiza
    if numero > mayor:
        mayor = numero
#Imprime el resultado del mayor numero ingresado
print(f"El mayor de los {n} numeros ingresados es {mayor}")
