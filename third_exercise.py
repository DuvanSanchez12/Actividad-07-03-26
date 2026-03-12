# Regla 1: fiebre (F) y tos (T) -> gripe (G)
# Regla 2: gripe (G) -> descanso (D)
rules = [
    (['fiebre', 'tos'], 'gripe'),
    (['gripe'], 'descanso')
]

# Hechos iniciales: Paciente con fiebre y tos
facts = {'fiebre', 'tos'}

print(f"Hechos iniciales: {facts}")

# Proceso de encadenamiento hacia adelante (Forward Chaining)
# El algoritmo repite el proceso hasta que no se infieran nuevos hechos
nuevos_hechos = True
while nuevos_hechos:
    nuevos_hechos = False
    for conds, concl in rules:
        # Si todas las condiciones están en los hechos y la conclusión no estaba ya
        if all(c in facts for c in conds) and concl not in facts:
            facts.add(concl)
            print(f"Inferencia realizada: Como tiene {conds}, entonces tiene {concl}")
            nuevos_hechos = True

# Resultado final
print("-" * 40)
print(f"Conjunto final de hechos: {facts}")

if 'descanso' in facts:
    print("Conclusion: El paciente necesita descanso.")