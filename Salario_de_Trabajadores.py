#Danya Natalie Lopez De la torre - 250254
#Calcula el salario de n trabajadores

# Solicita cuántos trabajadores
n = int(input("Ingrese la cantidad de trabajadores: "))

# Acumuladores
salarios_texto = ""
total_trabajadores = 0

# Fase de entrada: calcular salarios y acumular texto
for i in range(1, n + 1):
    horas = float(input(f"Ingrese las horas trabajadas por el trabajador {i}: "))
    if horas <= 40:
        salario = horas * 20
    else:
        salario = (40 * 20) + ((horas - 40) * 25)

    # Acumula la línea de salida para después imprimirla toda junta
    salarios_texto += f"Trabajador {i}: Salario = ${salario:.2f}\n"
    total_trabajadores += 1

# Fase de salida: imprimir todos los salarios
print("\n-- Salarios de los trabajadores --")
print(salarios_texto, end="")  # end="" evita línea extra

# Estadísticas finales
print(f"Total de trabajadores: {total_trabajadores}")
