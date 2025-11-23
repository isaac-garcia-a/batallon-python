from batallon.escuadra import Escuadra
from batallon.soldado import Soldado
from batallon.enums import TipoEscuadra, RangoSoldado

def test_agregar_y_remover_y_aptos():
    e = Escuadra("Bravo", 2, TipoEscuadra.RECONOCIMIENTO)
    s1 = Soldado("A", 19, RangoSoldado.RECLUTA)
    s2 = Soldado("B", 17, RangoSoldado.RECLUTA)
    # s2 es menor a la edad mínima por defecto (18)
    assert e.agregarSoldado(s1) is True
    # agregar s2 debería fallar por edad
    assert e.agregarSoldado(s2) is False
    assert e.contarSoldados() == 1

    aptos = e.obtenerSoldadosAptos()
    assert len(aptos) == 1
    assert aptos[0].nombre == "A"

    # remover
    assert e.removerSoldadoPorNombre("A") is True
    assert e.contarSoldados() == 0
