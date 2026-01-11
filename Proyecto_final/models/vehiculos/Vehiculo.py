from abc import abstractmethod

from ..interfacez.Movible import Movible
from ..personas.Conductor import Conductor


class Vehiculo(Movible):
    def __init__(self, placa: str, modelo: str, motor: str) -> None:
        if isinstance(placa, str) and placa.strip():
            self.__placa = placa.upper()
        else:
            raise ValueError("La placa no debe ser un texto vacio")

        if isinstance(modelo, str) and modelo.strip():
            self.__modelo = modelo.title()
        else:
            raise ValueError("El modelo no debe ser un texto vacio")

        if isinstance(motor, str) and motor.strip():
            self.__motor = motor.upper()
        else:
            raise ValueError("El motor no debe ser un texto vacio")
        self.__conductor = None

    @property
    def placa(self) -> str:
        return self.__placa

    @property
    def modelo(self) -> str:
        return self.__modelo

    @property
    def motor(self) -> str:
        return self.__motor

    @modelo.setter
    def modelo(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self.__modelo = valor.title()
        else:
            raise ValueError("El modelo no debe ser un texto vacio")

    @motor.setter
    def motor(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self.__motor = valor.upper()
        else:
            raise ValueError("El motor no debe ser un texto vacio")

    def asignar_conductor(self, conductor) -> None:
        if isinstance(conductor, Conductor):
            self.__conductor = conductor
            print(f"Conductor {conductor.nombre} asignado al vehiculo {self.placa}")
        else:
            raise ValueError(
                "El conductor debe ser una instancia de la clase Conductor"
            )

    @abstractmethod
    def iniciar_jornada(self) -> bool:
        pass

    def mover(self) -> None:
        print(f"El vehiculo {self.placa} se esta moviendo")
