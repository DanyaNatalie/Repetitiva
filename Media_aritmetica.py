#Danya Natalie Lopez De la torre - 250254
#Media aritmetica de N numeros

#Solicita al usuario ingresar la cantidad de numeros
n = int(input("Ingrese la cantidad de numeros para calcular la media aritmetica: "))
#Inicializa la variable suma
suma = 0
#Crea un ciclo que recorra los numeros desde 1 hasta N
for i in range(n):
    #Solicita al usuario ingresar un numero
    numero = float(input(f"Ingrese el numero {i + 1}: "))
    #Suma el numero ingresado a la variable suma
    suma += numero
#Calcula la media aritmetica
media = suma / n
#Imprime el resultado de la media aritmetica
print(f"La media aritmetica de los {n} numeros ingresados es {media}")

