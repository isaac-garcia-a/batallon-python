from dataclasses import dataclass
from typing import ClassVar
from batallon.enums import RangoSoldado

@dataclass
class Soldado:
    nombre: str
    edad: int
    rango: RangoSoldado
    estadoSalud: str = "APTO"

    # atributo estático
    edadMinimaServicio: ClassVar[int] = 18

    # Métodos requeridos
    def entrenar(self) -> str:
        # Acción simulada de entrenamiento
        return f"{self.nombre} está entrenando."

    def asignarRango(self, nuevoRango: RangoSoldado) -> None:
        if not isinstance(nuevoRango, RangoSoldado):
            raise TypeError("nuevoRango debe ser un RangoSoldado")
        self.rango = nuevoRango

    def marcarComoHerido(self) -> None:
        self.estadoSalud = "HERIDO"

    def esAptoParaMision(self) -> bool:
        return (self.edad >= Soldado.edadMinimaServicio) and (self.estadoSalud.upper() == "APTO")

    def descripcion(self) -> str:
        return f"{self.nombre} - {self.edad} años - Rango: {self.rango.name} - Estado: {self.estadoSalud}"

    @staticmethod
    def cambiarEdadMinimaServicio(nuevaEdad: int) -> None:
        if nuevaEdad <= 0:
            raise ValueError("La edad mínima debe ser mayor que 0")
        Soldado.edadMinimaServicio = nuevaEdad
