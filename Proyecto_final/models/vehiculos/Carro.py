from .Vehiculo import Vehiculo


class Carro(Vehiculo):
    def __init__(
        self, placa: str, modelo: str, motor: str, tecnomecanica: bool
    ) -> None:
        super().__init__(placa, modelo, motor)
        if isinstance(tecnomecanica, bool):
            self.__tecnomecanica = tecnomecanica
        else:
            raise ValueError("tecnomecanica debe ser un valor booleano")

    @property
    def tecnomecanica(self) -> bool:
        return self.__tecnomecanica

    @tecnomecanica.setter
    def tecnomecanica(self, valor: bool) -> None:
        if isinstance(valor, bool):
            self.__tecnomecanica = valor
        else:
            raise ValueError("tecnomecanica debe ser un valor booleano")

    def iniciar_jornada(self) -> bool:
        if self.__tecnomecanica:
            return True
        return False