"""Pruebas del registro de gastos (incompletas: agregue las que faltan)."""
import time

import pytest

from gastos import categorias_frecuentes, registrar_gasto, total_por_categoria


def test_registrar_gasto_lo_agrega_a_la_lista():
    gastos = []
    registrar_gasto(gastos, "almuerzo", 18000, "comida")
    assert gastos == [{"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"}]


def test_total_por_categoria_suma_por_separado():
    gastos = [
        {"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"},
        {"descripcion": "bus", "monto": 3200, "categoria": "transporte"},
        {"descripcion": "cena", "monto": 25000, "categoria": "comida"},
    ]
    assert total_por_categoria(gastos) == {"comida": 43000, "transporte": 3200}


# TODO (Parte A2): agregue pruebas para
#   - registrar_gasto con monto 0 o negativo (debe lanzar ValueError)
#   - supera_presupuesto (caso True y caso False)
#   - categorias_frecuentes con una lista pequeña
#   - importar_gastos con un texto JSON válido y con un texto inválido
#   - codigo_reporte (6 dígitos)


@pytest.mark.rendimiento
def test_categorias_frecuentes_en_veinte_mil_gastos_es_rapido():
    # Arrange: 20 000 gastos repartidos en 2 000 categorías (10 de cada una).
    gastos = [{"descripcion": "g", "monto": 1000, "categoria": f"cat{i % 2000}"}
              for i in range(20_000)]
    # Act: medimos el tiempo.
    inicio = time.perf_counter()
    resultado = categorias_frecuentes(gastos, 10)
    duracion = time.perf_counter() - inicio
    # Assert: resultado correcto y en menos de medio segundo.
    assert len(resultado) == 2000
    assert duracion < 0.5, f"Tardó {duracion:.2f} s (límite: 0.5 s)"
