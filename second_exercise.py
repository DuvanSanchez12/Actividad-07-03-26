# Datos de prueba: Inventario de la tienda
productos = [
    {"nombre": "Pan", "stock": 10, "tipo": "Basico"},
    {"nombre": "Reloj", "stock": 0, "tipo": "Lujo"}
]

# 1. Cuantificador universal = ¿Todos tienen stock > 0?
# ∀x (Producto(x) → Stock(x) > 0)
todos_con_stock = all(p["stock"] > 0 for p in productos)

# 2. Cuantificador Existencial = ¿Al menos uno es "Lujo"?
# ∃x (Producto(x) ∧ Tipo(x) == "Lujo")
existe_lujo = any(p["tipo"] == "Lujo" for p in productos)

# Resultados
print(f"¿Todos los productos tienen stock? {todos_con_stock}")
print(f"¿Existe algún producto de lujo? {existe_lujo}")