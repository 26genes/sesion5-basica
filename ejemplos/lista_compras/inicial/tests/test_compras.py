"""Pruebas de la lista de compras (versión inicial: pocas pruebas)."""
import time

import pytest

from compras import aplicar_descuento, buscar_repetidos, calcular_total

# Lista de ejemplo reutilizada por varias pruebas.
CANASTA = [
    {"nombre": "pan", "precio": 2000, "cantidad": 3},
    {"nombre": "leche", "precio": 4500, "cantidad": 2},
]


def test_calcular_total_suma_precio_por_cantidad():
    assert calcular_total(CANASTA) == 15000  # 6000 + 9000


def test_aplicar_descuento_del_diez_por_ciento():
    assert aplicar_descuento(15000, 10) == 13500


@pytest.mark.rendimiento
def test_buscar_repetidos_en_diez_mil_nombres_es_rapido():
    # Arrange: 10 000 nombres; cada uno aparece dos veces.
    nombres = [f"producto{i % 5000}" for i in range(10_000)]
    # Act: medimos cuánto tarda la función.
    inicio = time.perf_counter()
    repetidos = buscar_repetidos(nombres)
    duracion = time.perf_counter() - inicio
    # Assert: resultado correcto Y en menos de medio segundo.
    assert len(repetidos) == 5000
    assert duracion < 0.5, f"Tardó {duracion:.2f} s (límite: 0.5 s)"
