from itertools import combinations

# -----------------------------
# 1. Datos del problema
# -----------------------------

# Días y bloques
days = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"]
blocks = ["Mañana", "Tarde"]

# Demanda x_{d,j} obtenida del sondeo
# demand[d][j]  (d: 0..5, j: 0..1)
demand = [
    [11, 8],   # Lunes   (mañana, tarde)
    [10, 13],  # Martes
    [10, 14],  # Miércoles
    [10, 12],  # Jueves
    [12, 14],  # Viernes
    [9, 8],    # Sábado
]

# Construimos una lista con todas las jornadas (d, j, demanda)
# d: índice del día, j: índice del bloque
jornadas = []
for d in range(len(days)):
    for j in range(len(blocks)):
        jornadas.append((d, j, demand[d][j]))


# -----------------------------
# 2. Enumeración de soluciones
# -----------------------------

total_combinaciones = 0       # C(12, 3)
combinaciones_validas = 0     # las que cumplen todas las restricciones

best_valor = -1
mejores_combinaciones = []

# Combinaciones de 3 jornadas de las 12 disponibles
for combo in combinations(jornadas, 3):
    total_combinaciones += 1

    # combo es una tupla de 3 elementos: ( (d1, j1, val1), (d2, j2, val2), (d3, j3, val3) )

    # Restricción 2: máximo una jornada por día
    dias_usados = {d for (d, j, val) in combo}
    if len(dias_usados) < 3:
        # Hay al menos dos jornadas en el mismo día -> NO válida
        continue

    # Restricción 3: al menos una jornada en la mañana
    hay_manana = any(j == 0 for (d, j, val) in combo)
    if not hay_manana:
        continue

    # Si llegó aquí, la combinación es válida
    combinaciones_validas += 1

    # Calculamos el valor de la función objetivo para esta combinación
    valor = sum(val for (d, j, val) in combo)

    # Actualizamos mejor solución
    if valor > best_valor:
        best_valor = valor
        mejores_combinaciones = [combo]
    elif valor == best_valor:
        mejores_combinaciones.append(combo)


# -----------------------------
# 3. Impresión de resultados
# -----------------------------

print("Total de combinaciones posibles (12 choose 3):", total_combinaciones)
print("Combinaciones válidas (que cumplen las restricciones):", combinaciones_validas)
print("Mejor valor de la función objetivo (estudiantes atendidos):", best_valor)
print("Número de combinaciones óptimas:", len(mejores_combinaciones))
print()

for idx, combo in enumerate(mejores_combinaciones, start=1):
    print(f"Solución óptima #{idx}:")
    total_estudiantes = 0
    for (d, j, val) in combo:
        dia = days[d]
        bloque = blocks[j]
        print(f"  - {dia} {bloque}: {val} estudiantes")
        total_estudiantes += val
    print("  Total estudiantes:", total_estudiantes)
    print()
