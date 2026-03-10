from __future__ import annotations
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from Copia import Copia

class Libro:    
    def __init__(self, isbn: str, titulo: str, autor: str):
        self.__isbn: str = isbn
        self.__titulo: str = titulo
        self.__autor: str = autor
        self.__copias: List[Copia] = []

    @property
    def isbn(self) -> str:
        return self.__isbn

    @property
    def titulo(self) -> str:
        return self.__titulo
    
    @property
    def autor(self) -> str:
        return self.__autor

    def agregar_copia(self, id_copia: str, ubicacion: str) -> Copia:
        from Copia import Copia
        copia = Copia(id_copia, self, ubicacion)
        self.__copias.append(copia)
        return copia
    
    def obtener_disponibles(self) -> List[Copia]:
        return self.__copias
