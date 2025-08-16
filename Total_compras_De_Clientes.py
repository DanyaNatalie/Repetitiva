#Danya Natalie Lopez De la torre - 250254
#Calcula cual fue el monto final de cobros que realizo un cajero de una tienda

#Inicializa la variable total
total = 0
#Solicita al usuario ingresar el numero de compras
compras = int(input("Ingrese el numero de compras realizadas: "))
#Crea un ciclo que recorra las compras
for i in range(compras):
    #Solicita al usuario ingresar el monto de la compra
    monto = float(input(f"Ingrese el monto de la compra {i + 1}: "))
    #Suma el monto ingresado a la variable total
    total += monto
#Imprime el resultado del total de cobros
print(f"El total de cobros realizados por el cajero es {total}")
