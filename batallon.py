from typing import List, ClassVar
from batallon.peloton import Peloton
from batallon.enums import TipoBatallon

class Batallon:
    # atributo estático
    codigoOTAN: ClassVar[str] = "OTAN-0000"

    def __init__(self, nombre: str, ubicacion: str, tipo: TipoBatallon):
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.tipo = tipo
        self.pelotones: List[Peloton] = []

    # Métodos requeridos
    def agregarPeloton(self, p: Peloton) -> bool:
        if not isinstance(p, Peloton):
            return False
        self.pelotones.append(p)
        return True

    def removerPelotonPorNombre(self, nombre: str) -> bool:
        inicial = len(self.pelotones)
        self.pelotones = [p for p in self.pelotones if p.nombre.lower() != nombre.lower()]
        return len(self.pelotones) < inicial

    def contarPelotones(self) -> int:
        return len(self.pelotones)

    def contarTotalSoldados(self) -> int:
        return sum(p.contarTotalSoldados() for p in self.pelotones)

    def generarReporteResumen(self) -> str:
        return (
            f"Batallón {self.nombre}\\n"
            f"Ubicación: {self.ubicacion}\\n"
            f"Tipo: {self.tipo.name}\\n"
            f"Pelotones: {self.contarPelotones()}\\n"
            f"Soldados totales: {self.contarTotalSoldados()}\\n"
            f"Codigo OTAN: {Batallon.codigoOTAN}"
        )

    @staticmethod
    def cambiarCodigoOTAN(nuevoCodigo: str) -> None:
        if not nuevoCodigo:
            raise ValueError("El código no puede estar vacío")
        Batallon.codigoOTAN = nuevoCodigo

    def __str__(self):
        return f"Batallón {self.nombre} ({self.tipo.name}) - {self.contarPelotones()} pelotones"
