from services.conductor_service import ConductorService
from services.vehiculo_service import VehiculoService


def main():
    vehiculo_service = VehiculoService()
    conductor_service = ConductorService()
    vehiculo_service.registrar_moto("ABC123", "YBR", "125cc", "Urban", True)
    vehiculo_service.registrar_moto("XYZ789", "NMAX", "150cc", "Deportiva", False)
    vehiculo_service.registrar_carro("CAR111", "2020", "1.8L", True)
    vehiculo_service.registrar_carro("CAR222", "2018", "2.0L", False)
    vehiculo_service.registrar_camion("CAM01", "FH", "Diesel", 10000)
    vehiculo_service.registrar_camion("CAM02", "XF", "Diesel", 5000)

    conductor_service.registrar_conductor("Juan Perez", "12345678", "A1")
    conductor_service.registrar_conductor("Maria Gomez", "87654321", "B2")

    vehiculo_service.listar_vehiculos()
    vehiculo_service.asignar_conductor_a_vehiculo(
        "CAR111", conductor_service.buscar_conductor_por_documento("1234568")
    )  # Documento incorrecto
    vehiculo_service.asignar_conductor_a_vehiculo(
        "CAR111", conductor_service.buscar_conductor_por_documento("12345678")
    )  # Asignacion correcta

    vehiculo_service.iniciar_jornada_vehiculo("CAR222")  # Tecnomecanica False
    vehiculo_service.iniciar_jornada_vehiculo("CAM01")  # Capacidad suficiente


if __name__ == "__main__":
    main()
