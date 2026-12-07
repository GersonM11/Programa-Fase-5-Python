# Programa-Fase-5-Python
Una matriz registra las horas trabajadas por un equipo  durante la semana con el siguiente formato:  [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]  Se requiere calcular el total de horas semanales por persona y clasificar  su jornada laboral. 
# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Ana",    8, 9, 4, 10, 8],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura",  9, 10, 9, 10, 9],
    ["Pedro",  7, 6, 8, 7, 8],
]


def calcular_total(fila):
    """Suma las horas de lunes a viernes (se salta el nombre)."""
    total = 0
    for horas in fila[1:]:
        total += horas
    return total


def clasificar_jornada(total):
    """Más de 40 horas es Sobretiempo; si no, Horario estándar."""
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


# Salida
for fila in equipo:
    nombre = fila[0]
    total = calcular_total(fila)
    clasificacion = clasificar_jornada(total)
    print(f"{nombre} | Total: {total} horas | {clasificacion}")
