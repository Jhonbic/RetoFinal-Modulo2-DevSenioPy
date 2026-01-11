from .Vehiculo import Vehiculo

class Moto(Vehiculo):
    def __init__(self, placa: str, modelo: str, motor: str, tipo:str, tiene_casco: bool) -> None:
        super().__init__(placa, modelo, motor)
        if isinstance(tipo, str) and tipo.strip():
            self.__tipo = tipo.title()
        else:
            raise ValueError("El tipo no debe ser un texto vacio")
        
        if isinstance(tiene_casco, bool):
            self.__tiene_casco = tiene_casco
        else:
            raise ValueError("tiene_casco debe ser un valor booleano")
        
    @property
    def tipo(self) -> str:
        return self.__tipo
    
    @property
    def tiene_casco(self) -> bool:
        return self.__tiene_casco
    
    @tipo.setter
    def tipo(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self.__tipo = valor.title()
        else:
            raise ValueError("El tipo no debe ser un texto vacio")
    @tiene_casco.setter
    def tiene_casco(self, valor: bool) -> None:    
        if isinstance(valor, bool):
            self.__tiene_casco = valor
        else:
            raise ValueError("tiene_casco debe ser un valor booleano")

    def iniciar_jornada(self) -> bool:
        if self.__tiene_casco:
            return True
        return False