"""Pruebas del registro de gastos (solución de referencia)."""
import time

import pytest

from gastos import (
    categorias_frecuentes,
    codigo_reporte,
    importar_gastos,
    obtener_token,
    registrar_gasto,
    supera_presupuesto,
    total_por_categoria,
)

GASTOS = [
    {"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"},
    {"descripcion": "bus", "monto": 3200, "categoria": "transporte"},
    {"descripcion": "cena", "monto": 25000, "categoria": "comida"},
]


def test_registrar_gasto_lo_agrega_a_la_lista():
    gastos = []
    registrar_gasto(gastos, "almuerzo", 18000, "comida")
    assert gastos == [{"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"}]


@pytest.mark.parametrize("monto", [0, -500])
def test_registrar_gasto_con_monto_no_positivo_lanza_error(monto):
    with pytest.raises(ValueError):
        registrar_gasto([], "error", monto, "otros")


def test_total_por_categoria_suma_por_separado():
    assert total_por_categoria(GASTOS) == {"comida": 43000, "transporte": 3200}


def test_supera_presupuesto_verdadero_y_falso():
    assert supera_presupuesto(GASTOS, 40000) is True   # total = 46 200
    assert supera_presupuesto(GASTOS, 50000) is False


def test_categorias_frecuentes_en_lista_pequena():
    assert categorias_frecuentes(GASTOS, 2) == ["comida"]
    assert categorias_frecuentes(GASTOS, 1) == ["comida", "transporte"]


def test_importar_gastos_desde_json_valido():
    texto = '[{"descripcion": "bus", "monto": 3200, "categoria": "transporte"}]'
    assert importar_gastos(texto) == [GASTOS[1]]


def test_importar_gastos_con_texto_invalido_devuelve_lista_vacia():
    assert importar_gastos("esto no es JSON") == []


def test_codigo_reporte_tiene_seis_digitos():
    codigo = codigo_reporte()
    assert len(codigo) == 6 and codigo.isdigit()


def test_obtener_token_lee_la_variable_de_entorno(monkeypatch):
    monkeypatch.setenv("API_TOKEN", "token-de-prueba")
    assert obtener_token() == "token-de-prueba"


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
