from enum import Enum

class RangoSoldado(Enum):
    RECLUTA = 1
    SOLDADO = 2
    CABO = 3
    SARGENTO = 4
    TENIENTE = 5

class TipoEscuadra(Enum):
    INFANTERIA = 1
    RECONOCIMIENTO = 2
    APOYO = 3

class TipoPeloton(Enum):
    ASALTO = 1
    ENTRENAMIENTO = 2
    APOYO = 3

class TipoBatallon(Enum):
    LIGERO = 1
    MECANIZADO = 2
    AEROTRANSPORTADO = 3
