from typing import List, ClassVar
from batallon.enums import TipoPeloton
from batallon.escuadra import Escuadra

class Peloton:
    # atributo estático
    maxEscuadras: ClassVar[int] = 6

    def __init__(self, nombre: str, comandante: str, tipo: TipoPeloton):
        self.nombre = nombre
        self.comandante = comandante
        self.tipo = tipo
        self.escuadras: List[Escuadra] = []

    # Métodos requeridos
    def agregarEscuadra(self, e: Escuadra) -> bool:
        if not isinstance(e, Escuadra):
            return False
        if len(self.escuadras) >= Peloton.maxEscuadras:
            return False
        self.escuadras.append(e)
        return True

    def removerEscuadraPorNombre(self, nombre: str) -> bool:
        inicial = len(self.escuadras)
        self.escuadras = [es for es in self.escuadras if es.nombre.lower() != nombre.lower()]
        return len(self.escuadras) < inicial

    def contarEscuadras(self) -> int:
        return len(self.escuadras)

    def contarTotalSoldados(self) -> int:
        return sum(e.contarSoldados() for e in self.escuadras)

    def esPelotonCompleto(self) -> bool:
        return len(self.escuadras) == Peloton.maxEscuadras

    @staticmethod
    def cambiarMaxEscuadras(nuevoMax: int) -> None:
        if nuevoMax <= 0:
            raise ValueError("El máximo debe ser mayor que 0")
        Peloton.maxEscuadras = nuevoMax

    def __str__(self):
        return f"Pelotón {self.nombre} comandado por {self.comandante} - {self.contarEscuadras()} escuadras"
