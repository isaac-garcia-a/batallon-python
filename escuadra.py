from typing import List, ClassVar
from batallon.enums import TipoEscuadra
from batallon.soldado import Soldado

class Escuadra:
    # atributo estático
    maxSoldadosPorEscuadra: ClassVar[int] = 10

    def __init__(self, nombre: str, numero: int, tipo: TipoEscuadra):
        self.nombre = nombre
        self.numero = numero
        self.tipo = tipo
        self.soldados: List[Soldado] = []

    # Métodos requeridos
    def agregarSoldado(self, s: Soldado):
        # regla 1: no puede estar herido
        if s.estadoSalud != "APTO":
            return False, f"NO agregado: el soldado está en estado '{s.estadoSalud}', debe ser APTO."
        # regla 2: edad mínima
        if s.edad < Soldado.edadMinimaServicio:
            return False, (
                f"NO agregado: la edad mínima es {Soldado.edadMinimaServicio} "
                f"y el soldado tiene {s.edad} años."
            )
        # regla 3: límite de escuadra
        if len(self.soldados) >= Escuadra.maxSoldadosPorEscuadra:
            return False, (
                f"NO agregado: la escuadra ya tiene el máximo permitido "
                f"({Escuadra.maxSoldadosPorEscuadra}) soldados."
            )
        # si pasa todas las reglas → se agrega
        self.soldados.append(s)
        return True, f"Soldado '{s.nombre}' agregado correctamente."


    def removerSoldadoPorNombre(self, nombre: str) -> bool:
        inicial = len(self.soldados)
        self.soldados = [sd for sd in self.soldados if sd.nombre.lower() != nombre.lower()]
        return len(self.soldados) < inicial

    def contarSoldados(self) -> int:
        return len(self.soldados)

    def tieneCapacidadDisponible(self) -> bool:
        return len(self.soldados) < Escuadra.maxSoldadosPorEscuadra

    def obtenerSoldadosAptos(self) -> List[Soldado]:
        return [s for s in self.soldados if s.esAptoParaMision()]

    @staticmethod
    def cambiarMaximoSoldados(nuevoMaximo: int) -> None:
        if nuevoMaximo <= 0:
            raise ValueError("El máximo debe ser mayor que 0")
        Escuadra.maxSoldadosPorEscuadra = nuevoMaximo

    def __str__(self):
        return f"Escuadra {self.nombre} (#{self.numero}) - Tipo {self.tipo.name} - {self.contarSoldados()} soldados"
