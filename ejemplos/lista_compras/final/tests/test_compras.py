"""Pruebas de la lista de compras (versión final)."""
import time

import pytest

from compras import (
    aplicar_descuento,
    buscar_repetidos,
    calcular_total,
    cargar_lista,
    es_admin,
)

# Lista de ejemplo reutilizada por varias pruebas.
CANASTA = [
    {"nombre": "pan", "precio": 2000, "cantidad": 3},
    {"nombre": "leche", "precio": 4500, "cantidad": 2},
]


def test_calcular_total_suma_precio_por_cantidad():
    assert calcular_total(CANASTA) == 15000  # 6000 + 9000


def test_calcular_total_de_lista_vacia_o_none_es_cero():
    assert calcular_total([]) == 0
    assert calcular_total(None) == 0


def test_aplicar_descuento_del_diez_por_ciento():
    assert aplicar_descuento(15000, 10) == 13500


@pytest.mark.parametrize("porcentaje", [-5, 101])
def test_aplicar_descuento_fuera_de_rango_lanza_error(porcentaje):
    with pytest.raises(ValueError):
        aplicar_descuento(15000, porcentaje)


def test_buscar_repetidos_devuelve_nombres_ordenados():
    assert buscar_repetidos(["pan", "leche", "pan", "arroz", "leche"]) == ["leche", "pan"]


def test_cargar_lista_desde_texto_json():
    texto = '[{"nombre": "pan", "precio": 2000, "cantidad": 1}]'
    assert cargar_lista(texto) == [{"nombre": "pan", "precio": 2000, "cantidad": 1}]


def test_es_admin_usa_la_variable_de_entorno(monkeypatch):
    # monkeypatch define la variable solo durante esta prueba.
    monkeypatch.setenv("ADMIN_PASSWORD", "s3cr3t0")
    assert es_admin("s3cr3t0") is True
    assert es_admin("otra") is False


def test_es_admin_sin_variable_de_entorno_es_falso(monkeypatch):
    monkeypatch.delenv("ADMIN_PASSWORD", raising=False)
    assert es_admin("") is False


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
