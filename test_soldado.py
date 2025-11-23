import pytest
from batallon.soldado import Soldado
from batallon.enums import RangoSoldado

def test_soldado_apto_y_no_apto():
    s = Soldado("Juan", 20, RangoSoldado.SOLDADO)
    assert s.esAptoParaMision() is True

    s.marcarComoHerido()
    assert s.esAptoParaMision() is False

def test_cambiar_edad_minima():
    original = Soldado.edadMinimaServicio
    try:
        Soldado.cambiarEdadMinimaServicio(25)
        s = Soldado("Ana", 23, RangoSoldado.RECLUTA)
        assert s.esAptoParaMision() is False
    finally:
        Soldado.edadMinimaServicio = original
