"""Registro de gastos personales (solución de referencia del taller)."""
import json
import os
import secrets
from collections import Counter


def obtener_token():
    """Lee el token del servicio de reportes desde una variable de entorno."""
    # bandit B105: los secretos no se escriben en el código fuente.
    return os.environ.get("API_TOKEN", "")


def registrar_gasto(gastos, descripcion, monto, categoria):
    """Agrega un gasto a la lista y lo devuelve. El monto debe ser positivo."""
    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero")
    gasto = {"descripcion": descripcion, "monto": monto, "categoria": categoria}
    gastos.append(gasto)
    return gasto


def total_por_categoria(gastos):
    """Devuelve un diccionario {categoria: suma de montos}."""
    totales = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totales[categoria] = totales.get(categoria, 0) + gasto["monto"]
    return totales


def supera_presupuesto(gastos, presupuesto):
    """Indica si la suma de todos los gastos supera el presupuesto."""
    # ruff E712 y F841: se devuelve directamente la comparación.
    total = sum(gasto["monto"] for gasto in gastos)
    return total > presupuesto


def categorias_frecuentes(gastos, minimo):
    """Devuelve, ordenadas, las categorías que aparecen al menos `minimo` veces."""
    # Rendimiento: Counter cuenta todo en una sola pasada (antes: list.count en un ciclo).
    conteo = Counter(gasto["categoria"] for gasto in gastos)
    return sorted(categoria for categoria, veces in conteo.items() if veces >= minimo)


def importar_gastos(texto):
    """Convierte un texto como '[{"descripcion": ..., "monto": ...}]' en una lista."""
    # bandit B307: json.loads en lugar de eval. ruff E722: excepción específica.
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        return []


def codigo_reporte():
    """Genera un código aleatorio de 6 dígitos para identificar un reporte."""
    # bandit B311: secrets es apto para seguridad; random no lo es.
    return str(100000 + secrets.randbelow(900000))
