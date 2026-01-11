from abc import ABC, abstractmethod

class Movible(ABC):
    @abstractmethod
    def mover(self, distancia: float) -> None:
        pass