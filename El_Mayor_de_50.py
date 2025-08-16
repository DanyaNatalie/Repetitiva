#Danya Natalie Lopez De la torre - 250254
#Obten el mayor de 50 numeros ingresados por el usuario

#Inicializa la variable mayor
mayor = None
#Crea un ciclo que recorra los numeros desde 1 hasta 50
for i in range(50):
    #Solicita al usuario ingresar un numero
    numero = int(input(f"Ingrese el numero {i + 1}: "))
    
    #Si es el primer numero ingresado, lo asigna como mayor
    if mayor is None or numero > mayor:
        mayor = numero  
#Imprime el resultado del mayor numero ingresado
print(f"El mayor de los 50 numeros ingresados es {mayor}")
