#Danya Natalie Lopez De la torre - 250254
#Calcular si un numero es divisor de otro

#Define los numeros a comparar
print("Para saber si un numero es divisor de otro")
numero = int(input("Ingrese un numero: "))
divisor = int(input("Ingrese el divisor: "))

#Verifica si el numero es divisible por el divisor
if numero % divisor == 0:
    print(f"{divisor} es un divisor de {numero}")
else:
    print(f"{divisor} no es un divisor de {numero}")
