"""Cálculo FOCO-R. Metodología: Indice-FOCO-R-Metodologia-2026-12-03.md.

8 ítems puntuables 0-4 (Nunca=0 ... Siempre=4). Ítems 2 y 5 protectores,
puntuación inversa. Cada dimensión F/O/C/R es la media de sus dos ítems
(0-4). Índice = (F+O+C+R)/16*100. Subíndice = dimensión/4*100.
Equivalente a suma de 8 ítems /32*100.
"""

ITEMS = [
    ("F", "¿Has comprado o invertido en algo deprisa por miedo a perder la oportunidad?", False),
    ("F", "¿Con qué frecuencia revisas los movimientos de tus cuentas y tarjetas?", True),
    ("O", "Cuando una oferta dice «solo hoy» o «quedan pocas plazas», ¿sientes presión por decidir ya?", False),
    ("O", "¿Te han contactado con urgencia (llamada, mensaje) para que enviaras dinero o datos?", False),
    ("C", "Antes de enviar dinero o datos a alguien que te contacta por mensaje, ¿verificas su identidad por otro canal?", True),
    ("C", "¿Has confiado en una inversión o negocio solo porque lo recomendaba alguien conocido o un famoso?", False),
    ("R", "Cuando algo te huele mal en una oferta, ¿has seguido adelante porque «era demasiado bueno para dejarlo pasar»?", False),
    ("R", "¿Has pensado alguna vez «a mí no me va a engañar nadie» antes de caer en un engaño o casi caer?", False),
]

DIMENSIONES = {
    "F": "Factores de Decisión",
    "O": "Oportunidad / Presión",
    "C": "Cognición (sesgos)",
    "R": "Racionalización",
}

PAUSAS = {
    "F": "Antes de pagar, nombra la emoción que te empuja (miedo a perder, prisa, vergüenza) y espera 24 horas: ninguna oportunidad legítima desaparece por verificarla un día.",
    "O": "La urgencia es la señal, no el motivo: cuelga, respira y contacta tú con la entidad por su canal oficial. Quien te presiona para decidir ya no quiere que verifiques.",
    "C": "Verifica por un segundo canal independiente: llama al número oficial, pregunta a una segunda persona y comprueba la identidad antes de enviar dinero o datos.",
    "R": "Si te huele mal, esa sensación es el dato: escribe en una frase por qué sería un engaño y qué perderías si lo fuera, antes de seguir adelante.",
}


def calcular(respuestas):
    """respuestas: lista de 8 enteros 0-4. Devuelve dict con índice y subíndices."""
    if len(respuestas) != 8:
        raise ValueError("Se necesitan exactamente 8 respuestas.")
    puntuaciones = []
    for valor, (_, _, protectora) in zip(respuestas, ITEMS):
        if not isinstance(valor, int) or not 0 <= valor <= 4:
            raise ValueError("Cada respuesta debe ser un entero entre 0 y 4.")
        puntuaciones.append(4 - valor if protectora else valor)
    dimensiones = {}
    for i, clave in enumerate(["F", "O", "C", "R"]):
        dimensiones[clave] = (puntuaciones[2 * i] + puntuaciones[2 * i + 1]) / 2
    indice = sum(dimensiones.values()) / 16 * 100
    subindices = {k: v / 4 * 100 for k, v in dimensiones.items()}
    dominante = max(dimensiones, key=dimensiones.get)
    return {
        "indice": indice,
        "dimensiones": dimensiones,
        "subindices": subindices,
        "dominante": dominante,
        "puntuaciones": puntuaciones,
    }


def banda(indice):
    """Bandas orientativas, sin puntos de corte validados: no es un diagnóstico."""
    if indice < 25:
        return "baja"
    if indice < 50:
        return "moderada"
    if indice < 75:
        return "alta"
    return "muy alta"
