from abc import ABC

class Persona(ABC):
    def __init__(self, nombre:str, documento:str) -> None:
        if isinstance(nombre, str) and nombre.strip():
            self.__nombre = nombre.title()
        else:
            raise ValueError("El nombre no debe ser un texto vacio")
        
        if isinstance(documento, str) and documento.strip():
            self.__documento = documento.upper()
        else:
            raise ValueError("El documento no debe ser un texto vacio")
        
    @property
    def nombre(self) -> str:
        return self.__nombre
    
    @property
    def documento(self) -> str:
        return self.__documento
    
    @nombre.setter
    def nombre(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self.__nombre = valor.title()
        else:
            raise ValueError("El nombre no debe ser un texto vacio")
        
    @documento.setter
    def documento(self, valor: str) -> None:    
        if isinstance(valor, str) and valor.strip():
            self.__documento = valor.upper()
        else:
            raise ValueError("El documento no debe ser un texto vacio")