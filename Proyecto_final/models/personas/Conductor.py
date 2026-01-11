from .Persona import Persona

class Conductor(Persona):
    def __init__(self, nombre: str, documento: str, licencia: str) -> None:
        super().__init__(nombre, documento)
        if isinstance(licencia, str) and licencia.strip():
            self.__licencia = licencia.upper()
        else:
            raise ValueError("La licencia no debe ser un texto vacio")
    
    @property
    def licencia(self) -> str:
        return self.__licencia
    
    @licencia.setter
    def licencia(self, valor: str) -> None:    
        if isinstance(valor, str) and valor.strip():
            self.__licencia = valor.upper()
        else:
            raise ValueError("La licencia no debe ser un texto vacio")