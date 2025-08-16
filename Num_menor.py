#Danya Natalie Lopez De la torre - 250254
#Encontrar el numero menor de n numeros

#Solicita al usuario ingresar la cantidad de numeros
n = int(input("Ingrese la cantidad de numeros para encontrar el menor: "))
#Inicializa la variable menor con un valor alto
menor = float('inf')
#Crea un ciclo que recorra los numeros desde 1 hasta N
for i in range(n):
    #Solicita al usuario ingresar un numero
    numero = float(input(f"Ingrese el numero {i + 1}: "))
    #Si el numero ingresado es menor que el actual menor, lo actualiza
    if numero < menor:
        menor = numero
#Imprime el resultado del menor numero ingresado
print(f"El menor de los {n} numeros ingresados es {menor}")
