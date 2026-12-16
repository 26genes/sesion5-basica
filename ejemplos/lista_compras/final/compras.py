"""Lista de compras: versión FINAL.

Misma funcionalidad que la versión inicial, después de atender
lo que reportaron ruff, la cobertura, la prueba de rendimiento y bandit.
"""
import hmac
import json
import os
from collections import Counter


def calcular_total(productos):
    """Suma precio x cantidad de cada producto de la lista."""
    if productos is None:  # ruff E711: comparar con None usando "is"
        return 0
    total = 0
    for producto in productos:
        total += producto["precio"] * producto["cantidad"]
    return total


def aplicar_descuento(total, porcentaje):
    """Aplica un descuento entre 0 y 100 % y redondea a 2 decimales."""
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return round(total * (1 - porcentaje / 100), 2)


def buscar_repetidos(nombres):
    """Devuelve, ordenados, los nombres que aparecen más de una vez."""
    # Counter recorre la lista UNA sola vez y cuenta cada nombre.
    conteo = Counter(nombres)
    return sorted(nombre for nombre, veces in conteo.items() if veces > 1)


def cargar_lista(texto):
    """Convierte un texto como '[{"nombre": "pan", ...}]' en una lista."""
    # json.loads solo interpreta datos; eval ejecutaría cualquier código.
    return json.loads(texto)


def es_admin(clave):
    """Indica si la clave recibida es la del administrador."""
    # La contraseña se lee de una variable de entorno, no del código.
    esperada = os.environ.get("ADMIN_PASSWORD", "")
    if not esperada:
        return False
    # compare_digest compara en tiempo constante.
    return hmac.compare_digest(clave, esperada)
