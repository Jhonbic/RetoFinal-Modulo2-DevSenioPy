from .Vehiculo import Vehiculo


class Camion(Vehiculo):
    def __init__(
        self, placa: str, modelo: str, motor: str, capacidad_carga: float
    ) -> None:
        super().__init__(placa, modelo, motor)
        if isinstance(capacidad_carga, (int, float)) and capacidad_carga > 0:
            self.__capacidad_carga = float(capacidad_carga)
        else:
            raise ValueError("capacidad_carga debe ser un numero positivo")

    @property
    def capacidad_carga(self) -> float:
        return self.__capacidad_carga

    @capacidad_carga.setter
    def capacidad_carga(self, valor: float) -> None:
        if isinstance(valor, (int, float)) and valor > 0:
            self.__capacidad_carga = float(valor)
        else:
            raise ValueError("capacidad_carga debe ser un numero positivo")

    def iniciar_jornada(self, peso_carga) -> bool:
        if peso_carga <= self.__capacidad_carga:
            return True
        return False
