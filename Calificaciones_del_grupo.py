# Danya Natalie Lopez De la Torre - 250254
# Calcula las calificaciones del grupo

# Variables acumuladoras
nombres = ()
calificaciones = ()
aprobados = 0
mayor_80 = 0

# Primera fase: recolección de datos
for i in range(1, 11):
    nombre = input(f"Ingrese el nombre del alumno {i}: ")
    nombres += (nombre,)
    c1 = float(input(f"Primera calificación de {nombre}: "))
    c2 = float(input(f"Segunda calificación de {nombre}: "))
    c3 = float(input(f"Tercera calificación de {nombre}: "))
    calificaciones += ((c1, c2, c3),)

# Segunda fase: impresión detallada por alumno
print("\n-- Resultados individuales --")
for i in range(10):
    nombre = nombres[i]
    c1, c2, c3 = calificaciones[i]
    promedio = (c1 + c2 + c3) / 3
    estado = "Aprobado" if promedio >= 60 else "Reprobado"
    print(f"Alumno {i+1}: {nombre}, Calificaciones: {c1}, {c2}, {c3}, Promedio: {promedio:.2f} - {estado}")
    if promedio >= 60:
        aprobados += 1
    if promedio >= 80:
        mayor_80 += 1

# Tercera fase: estadísticas finales
print("\n-- Estadísticas finales --")
print(f"Número de alumnos aprobados (≥60): {aprobados}")
print(f"Número de alumnos con promedio ≥80: {mayor_80}")