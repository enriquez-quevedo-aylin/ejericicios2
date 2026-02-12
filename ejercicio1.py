estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resultados = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante
    promedio = sum(calificaciones) / len(calificaciones)

    resultados[nombre] = {
        "promedio": promedio,
        "max": max(calificaciones),
        "min": min(calificaciones)
    }

print("Resultados:")
print(resultados)

mejor_estudiante = ""
mejor_promedio = 0

for nombre, datos in resultados.items():
    if datos["promedio"] > mejor_promedio:
        mejor_promedio = datos["promedio"]
        mejor_estudiante = nombre

print("\nEl estudiante con mejor promedio es:", mejor_estudiante)
print("Con promedio de:", mejor_promedio)
