from models.vehiculos.Camion import Camion
from models.vehiculos.Carro import Carro
from models.vehiculos.Moto import Moto
from models.vehiculos.Vehiculo import Vehiculo
from models.personas.Conductor import Conductor

class VehiculoService:
    def __init__(self) -> None:
        self.__motos: list[Moto] = []
        self.__camiones: list[Camion] = []
        self.__carros: list[Carro] = []

    def registrar_moto(
        self, placa: str, modelo: str, motor: str, tipo: str, tiene_casco: bool
    ) -> None:
        nueva_moto = Moto(placa, modelo, motor, tipo, tiene_casco)
        self.__motos.append(nueva_moto)
        print(f"Moto con placa {nueva_moto.placa} registrada exitosamente.")

    def registrar_camion(
        self, placa: str, modelo: str, motor: str, capacidad_carga: float
    ) -> None:
        nuevo_camion = Camion(placa, modelo, motor, capacidad_carga)
        self.__camiones.append(nuevo_camion)
        print(f"Camion con placa {nuevo_camion.placa} registrado exitosamente.")

    def registrar_carro(
        self, placa: str, modelo: str, motor: str, tecnomecanica: bool
    ) -> None:
        nuevo_carro = Carro(placa, modelo, motor, tecnomecanica)
        self.__carros.append(nuevo_carro)
        print(f"Carro con placa {nuevo_carro.placa} registrado exitosamente.")

    def listar_vehiculos(self) -> None:
        if self.__motos:
            print("Motos registradas:")
            for moto in self.__motos:
                print(
                    f"Placa: {moto.placa}, Modelo: {moto.modelo}, Motor: {moto.motor}"
                )
        else:
            print("No hay motos registradas.")
        if self.__camiones:
            print("Camiones registrados:")
            for camion in self.__camiones:
                print(
                    f"Placa: {camion.placa}, Modelo: {camion.modelo}, Motor: {camion.motor}, Capacidad de carga: {camion.capacidad_carga} kg"
                )
        else:
            print("No hay camiones registrados.")
        if self.__carros:
            print("Carros registrados:")
            for carro in self.__carros:
                print(
                    f"Placa: {carro.placa}, Modelo: {carro.modelo}, Motor: {carro.motor}, Tecnomecanica: {carro.tecnomecanica}"
                )
        else:
            print("No hay carros registrados.")

    def buscar_vehiculo_por_placa(self, placa: str) -> Vehiculo | None:
        for vehiculo in self.__motos + self.__camiones + self.__carros:
            if vehiculo.placa == placa.upper():
                return vehiculo
        print(f"No se ha encontrado el vehiculo con placa {placa}")
        return None

    def asignar_conductor_a_vehiculo(self, placa: str, conductor: Conductor) -> None:
        try:
            vehiculo = self.buscar_vehiculo_por_placa(placa)
            if conductor:
                vehiculo.asignar_conductor(conductor)
        except ValueError as e:
            print(e)

    def iniciar_jornada_vehiculo(self, placa: str) -> bool:
        vehiculo = self.buscar_vehiculo_por_placa(placa)
        if vehiculo:
            if isinstance(vehiculo, Camion):
                peso_carga = float(
                    input(f"Ingrese el peso de la carga para el camion {vehiculo.placa}: ")
                )
                if vehiculo.iniciar_jornada(peso_carga):
                    print(
                        f"La jornada del vehiculo {vehiculo.placa} ha iniciado correctamente."
                    )
                else:
                    print(
                        f"No se pudo iniciar la jornada del vehiculo {vehiculo.placa} el peso excede el limite."
                    )
            else:
                if vehiculo.iniciar_jornada():
                    print(
                        f"La jornada del vehiculo {vehiculo.placa} ha iniciado correctamente."
                    )
                else:
                    print(
                            f"No se pudo iniciar la jornada del vehiculo {vehiculo.placa}."
                        )
