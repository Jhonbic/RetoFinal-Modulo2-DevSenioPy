from typing import Optional

from models.personas.Conductor import Conductor


class ConductorService:
    def __init__(self) -> None:
        self.__conductores: list[Conductor] = []

    def registrar_conductor(self, nombre: str, documento: str, licencia: str) -> None:
        try:
            nuevo_conductor = Conductor(nombre, documento, licencia)
            if nuevo_conductor in self.__conductores:
                print(f"El conductor con documento {documento} ya esta registrado.")
            else:
                self.__conductores.append(nuevo_conductor)
                print(f"Conductor {nuevo_conductor.nombre} registrado exitosamente.")
        except ValueError:
            print("Error al registrar conductor, revise los datos ingresados")

    def listar_conductores(self) -> None:
        if not self.__conductores:
            print("No hay conductores registrados.")
        else:
            for conductor in self.__conductores:
                print(
                    f"Nombre: {conductor.nombre}, Documento: {conductor.documento}, Licencia: {conductor.licencia}"
                )

    def buscar_conductor_por_documento(self, documento: str) -> Optional[Conductor]:
        for conductor in self.__conductores:
            if conductor.documento == documento:
                return conductor
        print(f"No se encontro el conductor con documento {documento}")
        return None