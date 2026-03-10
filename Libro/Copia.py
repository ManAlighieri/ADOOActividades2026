from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Libro import Libro

class Copia:
    def __init__(self, id_copia: str, libro: Libro, ubicacion: str):
        self.__id_copia: str = id_copia
        self.__libro: Libro = libro
        self.__ubicacion: str = ubicacion 
        self.__estado: bool = True

    def get_estado(self) -> str:
        return "Disponible" if self.__estado else "Prestado"  # Fix: lógica invertida

    def prestar(self) -> bool:
        if self.__estado:
            self.__estado = False
            return True
        return False

    def devolver(self) -> None:
        self.__estado = True