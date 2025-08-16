#Danya Natalie Lopez De la torre - 250254
#El usuario no debe ingresar el numero 0

# Programa que pide un entero distinto de cero y muestra su recíproco
while True:
    try:
        num = int(input("Ingrese un entero diferente de cero: "))
        if num == 0:
            print("¡Error! El número no puede ser cero. Intente nuevamente.")
            continue
        break
    except ValueError:
        print("¡Error! Debe ingresar un número entero. Intente nuevamente.")

reciproco = 1 / num
print(f"El recíproco de {num} es {reciproco}")

