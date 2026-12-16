"""Lista de compras: versión INICIAL.

Este archivo contiene, a propósito, problemas de calidad que las
herramientas de la sesión van a detectar paso a paso:
ruff (estilo y errores), cobertura (pytest-cov), rendimiento y bandit.
"""
import json
import os

# Contraseña del administrador escrita directamente en el código.
ADMIN_PASSWORD = "admin123"


def calcular_total(productos):
    """Suma precio x cantidad de cada producto de la lista."""
    if productos == None:
        return 0
    total = 0
    for producto in productos:
        total += producto["precio"] * producto["cantidad"]
    return total


def aplicar_descuento(total, porcentaje):
    """Aplica un descuento entre 0 y 100 % y redondea a 2 decimales."""
    mensaje = "aplicando descuento"
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return round(total * (1 - porcentaje / 100), 2)


def buscar_repetidos(nombres):
    """Devuelve, ordenados, los nombres que aparecen más de una vez."""
    repetidos = []
    # Compara cada nombre con todos los demás: dos ciclos anidados.
    for i in range(len(nombres)):
        for j in range(i + 1, len(nombres)):
            if nombres[i] == nombres[j] and nombres[i] not in repetidos:
                repetidos.append(nombres[i])
    return sorted(repetidos)


def cargar_lista(texto):
    """Convierte un texto como '[{"nombre": "pan", ...}]' en una lista."""
    return eval(texto)


def es_admin(clave):
    """Indica si la clave recibida es la del administrador."""
    return clave == ADMIN_PASSWORD
