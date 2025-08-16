#Danya Natalie Lopez De la torre - 250254
#Calcula el factorial de un numero

#Solicita al usuario ingresar un numero
numero = int(input("Ingrese un numero para calcular su factorial: "))
#Inicializa la variable factorial
factorial = 1
#Crea un ciclo que recorra los numeros desde 1 hasta el numero ingresado
for i in range(1, numero + 1):
    #Multiplica el numero actual al factorial
    factorial *= i
#Imprime el resultado del factorial
print(f"El factorial de {numero} es {factorial}")
