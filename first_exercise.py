from sympy import symbols, Or, And, Implies
from sympy.logic.boolalg import truth_table

# Definimos las variables de la boveda
C, R, E = symbols('C R E')
# (Clave y retina) o si se usa llave de emergencia
expr = Or(And(C, R), E)

print(f"{'C':<5} {'R':<5} {'E':<5} | {'Abierta':<5}")
print("-" * 30)

for inputs, value in truth_table(expr, [C, R, E]):
    # Convertimos cada valor de sympy a booleano de python y luego a int
    c_val, r_val, e_val = [int(bool(i)) for i in inputs]
    abierta_val = int(bool(value))
    
    print(f"{c_val:<5} {r_val:<5} {e_val:<5} | {abierta_val:<5}")