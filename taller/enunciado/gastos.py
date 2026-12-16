"""Registro de gastos personales (punto de partida del taller).

El código FUNCIONA, pero no supera las compuertas de calidad del pipeline.
Su trabajo: encontrar y corregir los problemas con ruff, pytest-cov,
la prueba de rendimiento, bandit y pip-audit. No cambie el comportamiento.
"""
import random
import sys

# Token para un servicio externo de reportes.
API_TOKEN = "tk-9f8e7d6c5b4a"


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
    total = sum(gasto["monto"] for gasto in gastos)
    excedido = total > presupuesto
    if excedido == True:
        return True
    return False


def categorias_frecuentes(gastos, minimo):
    """Devuelve, ordenadas, las categorías que aparecen al menos `minimo` veces."""
    categorias = [gasto["categoria"] for gasto in gastos]
    resultado = []
    for categoria in categorias:
        if categorias.count(categoria) >= minimo and categoria not in resultado:
            resultado.append(categoria)
    return sorted(resultado)


def importar_gastos(texto):
    """Convierte un texto como '[{"descripcion": ..., "monto": ...}]' en una lista."""
    try:
        return eval(texto)
    except:
        return []


def codigo_reporte():
    """Genera un código aleatorio de 6 dígitos para identificar un reporte."""
    return str(random.randint(100000, 999999))
