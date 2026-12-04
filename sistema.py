
"""
Software FJ - Sistema Integral de Gestión
Módulo central de clientes, servicios y reservas.

Universidad Nacional Abierta y a Distancia
Programa: Ingeniería de Sistemas
Curso: Programación - 213023
Grupo: 28
"""

import logging

from pathlib import Path
from functools import wraps

from entidades import Cliente
from servicios import Servicio
from reservas import Reserva, EstadoReserva

from excepciones import (
    SistemaError,
    DatosInvalidosError,
    ClienteDuplicadoError,
    ClienteNoEncontradoError,
    ServicioDuplicadoError,
    ServicioNoEncontradoError,
    ReservaInvalidaError,
    ReservaNoEncontradaError
)


# ==========================================
# LOGGING CONFIGURATION
# ==========================================

RUTA_LOGS = Path(__file__).resolve().parent / "logs"
RUTA_LOGS.mkdir(parents=True, exist_ok=True)

ARCHIVO_LOG = RUTA_LOGS / "sistema.log"

logger = logging.getLogger("SoftwareFJ")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:

    manejador = logging.FileHandler(
        ARCHIVO_LOG,
        encoding="utf-8"
    )

    formato = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    manejador.setFormatter(formato)
    logger.addHandler(manejador)


# ==========================================
# EXCEPTION HANDLING DECORATOR
# ==========================================

def controlar_operacion(funcion):
    """Registra errores y eventos de cada operación."""

    @wraps(funcion)
    def ejecutar(*args, **kwargs):

        try:
            resultado = funcion(*args, **kwargs)

        except SistemaError:
            logger.exception(
                "Controlled error in %s.",
                funcion.__name__
            )
            raise

        except Exception as error:
            logger.exception(
                "Unexpected error in %s.",
                funcion.__name__
            )

            raise SistemaError(
                "An unexpected system error occurred."
            ) from error

        else:
            logger.info(
                "Operation completed: %s.",
                funcion.__name__
            )

            return resultado

        finally:
            logger.info(
                "Operation finished: %s.",
                funcion.__name__
            )

    return ejecutar


# ==========================================
# CENTRAL MANAGEMENT SYSTEM
# ==========================================

class SistemaGestion:
    """Central management system for Software FJ."""

    def __init__(self):

        self.__clientes = []
        self.__servicios = []
        self.__reservas = []

        logger.info(
            "Software FJ management system initialized."
        )

    # ======================================
    # ENCAPSULATION
    # ======================================

    @property
    def clientes(self):
        return tuple(self.__clientes)

    @property
    def servicios(self):
        return tuple(self.__servicios)

    @property
    def reservas(self):
        return tuple(self.__reservas)

    # ======================================
    # CUSTOMER MANAGEMENT
    # ======================================

    @controlar_operacion
    def registrar_cliente(
        self,
        identificacion,
        nombre,
        correo,
        telefono
    ):

        cliente = Cliente(
            identificacion,
            nombre,
            correo,
            telefono
        )

        for existente in self.__clientes:

            if existente.identificacion == cliente.identificacion:

                raise ClienteDuplicadoError(
                    "Customer ID already exists."
                )

        self.__clientes.append(cliente)

        logger.info("New customer registered.")

        return cliente

    @controlar_operacion
    def buscar_cliente(self, identificacion):

        identificacion = str(identificacion).strip()

        for cliente in self.__clientes:

            if cliente.identificacion == identificacion:
                return cliente

        raise ClienteNoEncontradoError(
            "Customer not found."
        )

    def listar_clientes(self):

        return [
            cliente.mostrar_informacion()
            for cliente in self.__clientes
        ]

    # ======================================
    # SERVICE MANAGEMENT
    # ======================================

    @controlar_operacion
    def registrar_servicio(self, servicio):

        if not isinstance(servicio, Servicio):

            raise DatosInvalidosError(
                "A valid service object is required."
            )

        for existente in self.__servicios:

            if existente.identificacion == servicio.identificacion:

                raise ServicioDuplicadoError(
                    "Service ID already exists."
                )

        self.__servicios.append(servicio)

        logger.info(
            "Service registered: %s.",
            servicio.identificacion
        )

        return servicio

    @controlar_operacion
    def crear_servicio(self, clase_servicio, *args, **kwargs):
        """Crea y registra servicios especializados."""

        if (
            not isinstance(clase_servicio, type)
            or not issubclass(clase_servicio, Servicio)
        ):

            raise DatosInvalidosError(
                "Invalid service type."
            )

        servicio = clase_servicio(*args, **kwargs)

        return self.registrar_servicio(servicio)

    @controlar_operacion
    def buscar_servicio(self, identificacion):

        identificacion = str(identificacion).strip()

        for servicio in self.__servicios:

            if servicio.identificacion == identificacion:
                return servicio

        raise ServicioNoEncontradoError(
            "Service not found."
        )

    def listar_servicios(self):

        return [
            servicio.mostrar_informacion()
            for servicio in self.__servicios
        ]

    # ======================================
    # RESERVATION MANAGEMENT
    # ======================================

    @controlar_operacion
    def crear_reserva(
        self,
        identificacion,
        id_cliente,
        id_servicio,
        duracion,
        impuesto=0,
        descuento=0
    ):

        cliente = self.buscar_cliente(id_cliente)
        servicio = self.buscar_servicio(id_servicio)

        reserva = Reserva(
            identificacion,
            cliente,
            servicio,
            duracion,
            impuesto,
            descuento
        )

        for existente in self.__reservas:

            if existente.identificacion == reserva.identificacion:

                raise ReservaInvalidaError(
                    "Reservation ID already exists."
                )

        self.__reservas.append(reserva)

        logger.info(
            "Reservation created: %s.",
            reserva.identificacion
        )

        return reserva

    @controlar_operacion
    def buscar_reserva(self, identificacion):

        identificacion = str(identificacion).strip()

        for reserva in self.__reservas:

            if reserva.identificacion == identificacion:
                return reserva

        raise ReservaNoEncontradaError(
            "Reservation not found."
        )

    @controlar_operacion
    def confirmar_reserva(self, identificacion):

        reserva = self.buscar_reserva(identificacion)

        return reserva.procesar("confirmar")

    @controlar_operacion
    def cancelar_reserva(self, identificacion):

        reserva = self.buscar_reserva(identificacion)

        return reserva.procesar("cancelar")

    def listar_reservas(self):

        return [
            reserva.mostrar_informacion()
            for reserva in self.__reservas
        ]

    # ======================================
    # POLYMORPHIC COST CALCULATION
    # ======================================

    @controlar_operacion
    def calcular_costo_servicio(
        self,
        identificacion,
        duracion,
        impuesto=0,
        descuento=0
    ):

        servicio = self.buscar_servicio(identificacion)

        return servicio.calcular_costo(
            duracion,
            impuesto,
            descuento
        )

    # ======================================
    # GENERAL STATISTICS
    # ======================================

    @controlar_operacion
    def obtener_estadisticas(self):

        pendientes = sum(
            reserva.estado == EstadoReserva.PENDIENTE
            for reserva in self.__reservas
        )

        confirmadas = sum(
            reserva.estado == EstadoReserva.CONFIRMADA
            for reserva in self.__reservas
        )

        canceladas = sum(
            reserva.estado == EstadoReserva.CANCELADA
            for reserva in self.__reservas
        )

        ingresos = sum(
            reserva.costo
            for reserva in self.__reservas
            if reserva.estado == EstadoReserva.CONFIRMADA
        )

        return {
            "customers": len(self.__clientes),
            "services": len(self.__servicios),
            "reservations": len(self.__reservas),
            "pending": pendientes,
            "confirmed": confirmadas,
            "cancelled": canceladas,
            "revenue": ingresos
        }

    # ======================================
    # LOG MANAGEMENT
    # ======================================

    @controlar_operacion
    def consultar_logs(self):

        with open(
            ARCHIVO_LOG,
            "r",
            encoding="utf-8"
        ) as archivo:

            return archivo.read()

    # ======================================
    # SAFE EXECUTION
    # ======================================

    def ejecutar_operacion(
        self,
        operacion,
        *args,
        **kwargs
    ):
        """Permite continuar después de un error."""

        try:

            if not callable(operacion):

                raise DatosInvalidosError(
                    "Invalid operation."
                )

            resultado = operacion(*args, **kwargs)

        except SistemaError as error:

            logger.error(
                "Controlled operation failure: %s",
                type(error).__name__
            )

            return False, str(error)

        except Exception as error:

            logger.exception(
                "Unexpected operation failure."
            )

            return False, (
                "Unexpected error: "
                f"{type(error).__name__}"
            )

        else:

            return True, resultado

        finally:

            logger.info(
                "Safe execution completed."
            )

    def cerrar_sistema(self):

        logger.info(
            "Software FJ system closed."
        )


# ==========================================
# INITIAL MODULE TEST
# ==========================================

if __name__ == "__main__":

    sistema = SistemaGestion()

    print("=" * 55)
    print("SOFTWARE FJ - MANAGEMENT SYSTEM")
    print("=" * 55)

    print("System initialized successfully.")
    print("Customer management: Ready")
    print("Service management: Ready")
    print("Reservation management: Ready")
    print("Exception handling: Ready")
    print("Logging system: Ready")
    print("Database: Not required")

    print("=" * 55)
    print(sistema.obtener_estadisticas())
    print("=" * 55)

    sistema.cerrar_sistema()
