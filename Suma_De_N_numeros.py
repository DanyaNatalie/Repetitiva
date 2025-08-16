#Danya Natalie Lopez De la torre - 250254
#Calcula la suma de N numeros

#Solicita al usuario ingresar la cantidad de numeros a sumar
n = int(input("Ingrese la cantidad de numeros a sumar: "))
#Inicializa la variable suma
suma = 0
#Crea un ciclo que recorra los numeros desde 1 hasta N
for i in range(n):
    #Solicita al usuario ingresar un numero
    numero = int(input(f"Ingrese el numero {i + 1}: "))
    #Suma el numero ingresado a la variable suma
    suma += numero
#Imprime el resultado de la suma
print(f"La suma de los {n} numeros ingresados es {suma}")



