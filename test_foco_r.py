"""Pruebas locales del cálculo FOCO-R. Ejecutar: python test_foco_r.py"""
from foco_r import banda, calcular

# Mínimo: nunca en riesgo, siempre en protectores (2 y 5) -> 0
r = calcular([0, 4, 0, 0, 4, 0, 0, 0])
assert r["indice"] == 0 and all(v == 0 for v in r["subindices"].values()), r

# Máximo: siempre en riesgo, nunca en protectores -> 100
r = calcular([4, 0, 4, 4, 0, 4, 4, 4])
assert r["indice"] == 100 and all(v == 100 for v in r["subindices"].values()), r

# Todo «A veces» (2): protectores inversos también dan 2 -> índice 50
r = calcular([2] * 8)
assert r["indice"] == 50 and all(v == 50 for v in r["subindices"].values()), r

# Caso mixto calculado a mano:
# respuestas [4,4, 3,1, 4,2, 0,2] -> puntuaciones [4,0, 3,1, 0,2, 0,2]
# F=2, O=2, C=1, R=1 -> índice (2+2+1+1)/16*100 = 37.5
# subíndices F=50, O=50, C=25, R=25; dominante F u O (empate, primero F)
r = calcular([4, 4, 3, 1, 4, 2, 0, 2])
assert r["indice"] == 37.5, r
assert r["subindices"] == {"F": 50.0, "O": 50.0, "C": 25.0, "R": 25.0}, r
assert r["dominante"] == "F", r

# Equivalencia con suma/32*100 de la metodología
r = calcular([1, 3, 2, 4, 0, 3, 2, 1])
assert abs(r["indice"] - sum(r["puntuaciones"]) / 32 * 100) < 1e-9, r

# Bandas orientativas
assert banda(0) == "baja" and banda(24.9) == "baja"
assert banda(25) == "moderada" and banda(50) == "alta" and banda(75) == "muy alta"

# Errores
for malo in ([1, 2, 3], [0, 0, 0, 0, 0, 0, 0, 5], [0, 0, 0, 0, 0, 0, 0, -1]):
    try:
        calcular(malo)
        raise AssertionError(f"debió fallar: {malo}")
    except ValueError:
        pass

print("OK: 7 grupos de casos superados (mínimo, máximo, medio, mixto, equivalencia, bandas, errores)")
