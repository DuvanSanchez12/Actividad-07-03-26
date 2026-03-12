# Datos del estudiante
estudiante = {
    "nombre": "Ana Garcia",
    "promedio": 8.5,
    "nivel_socioeconomico": 1  # Niveles: 1 (Muy bajo), 2 (Bajo), 3 (Medio), etc.
}

# Regla A: Promedio >= 9.0
regla_a = estudiante["promedio"] >= 9.0

# Regla B: Promedio > 8.0 Y Nivel Socioeconómico es 1 o 2
regla_b = (estudiante["promedio"] > 8.0) and (estudiante["nivel_socioeconomico"] in [1, 2])

# Verificación de elegibilidad (Regla A O Regla B)
es_elegible = regla_a or regla_b

# Resultado
print(f"Estudiante: {estudiante['nombre']}")
print(f"Cumple Regla A (Excelencia)? {regla_a}")
print(f"Cumple Regla B (Apoyo Social)? {regla_b}")
print("-" * 30)
print(f"Es elegible para la beca?: {'Si' if es_elegible else 'NO'}")   