#Danya Natalie Lopez De la torre - 250254
#Cuantos hombres y mujeres hay en un grupo de n personas

#Solicita al usuario ingresar el numero de personas
n = int(input("Ingrese el numero de personas: "))

#Inicializa las variables contador_hombres y contador_mujeres
contador_hombres = 0
contador_mujeres = 0

#Crea un ciclo que recorra las personas
for i in range(n):
    #Solicita al usuario ingresar el genero de la persona
    genero = input(f"Ingrese el genero de la persona {i + 1} (H para hombre, M para mujer): ").strip().upper()
    
    #Verifica si el genero es hombre o mujer y actualiza los contadores
    if genero == 'H':
        contador_hombres += 1
    elif genero == 'M':
        contador_mujeres += 1
    else:
        print("Genero no reconocido. Por favor ingrese H o M.")
#Imprime los resultados de los contadores
print(f"Total de hombres: {contador_hombres}")
print(f"Total de mujeres: {contador_mujeres}")
