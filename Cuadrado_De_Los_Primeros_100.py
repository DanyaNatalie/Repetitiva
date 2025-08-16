#Danya Natalie Lopez De la torre - 250254
#Cuadrado de los primeros 100 numeros

#define la variable donde estaran los numeros
cuadrado = 0

#Crea un ciclo que recorra los numeros del 1 al 100
for i in range(1, 101):
    #Calcula el cuadrado del numero actual
    cuadrado = i ** 2
    
    #Imprime el resultado del cuadrado
    print(f"El cuadrado de {i} es {cuadrado}")