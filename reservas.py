
"""
Software FJ - Sistema Integral de Gestión
Módulo de gestión y procesamiento de reservas.
"""

import logging

from datetime import datetime
from decimal import Decimal
from enum import Enum

from entidades import Entidad, Cliente
from servicios import Servicio, validar_numero

from excepciones import (
    SistemaError,
    DatosInvalidosError,
    ReservaInvalidaError,
    OperacionNoPermitidaError,
    ServicioNoDisponibleError,
    CalculoError
)


logger = logging.getLogger("SoftwareFJ")


class EstadoReserva(Enum):
    """Estados permitidos para una reserva."""

    PENDIENTE = "Pending"
    CONFIRMADA = "Confirmed"
    CANCELADA = "Cancelled"


class Reserva(Entidad):
    """Representa una reserva de un servicio."""

    def __init__(
        self,
        identificacion,
        cliente,
        servicio,
        duracion,
        impuesto=0,
        descuento=0
    ):
        super().__init__(identificacion)

        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError(
                "A valid customer is required."
            )

        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError(
                "A valid service is required."
            )

        self.__cliente = cliente
        self.__servicio = servicio

        try:
            self.__duracion = (
                servicio.validar_parametros(duracion)
            )

            self.__impuesto = validar_numero(
                impuesto, "tax", 0, 100
            )

            self.__descuento = validar_numero(
                descuento, "discount", 0, 100
            )

        except DatosInvalidosError as error:
            raise ReservaInvalidaError(
                "Invalid reservation parameters."
            ) from error

        self.__estado = EstadoReserva.PENDIENTE
        self.__fecha = datetime.now()
        self.__costo = Decimal("0.00")

    @property
    def cliente(self):
        return self.__cliente

    @property
    def servicio(self):
        return self.__servicio

    @property
    def duracion(self):
        return self.__duracion

    @property
    def impuesto(self):
        return self.__impuesto

    @property
    def descuento(self):
        return self.__descuento

    @property
    def estado(self):
        return self.__estado

    @property
    def fecha(self):
        return self.__fecha

    @property
    def costo(self):
        return self.__costo

    def calcular_costo(self):
        """Calcula el costo mediante polimorfismo."""

        try:
            total = self.servicio.calcular_costo(
                self.duracion,
                self.impuesto,
                self.descuento
            )

            if (
                not isinstance(total, Decimal)
                or not total.is_finite()
                or total < 0
            ):
                raise CalculoError(
                    "Invalid reservation cost."
                )

        except (SistemaError, ArithmeticError) as error:
            raise CalculoError(
                "Unable to calculate reservation cost."
            ) from error

        else:
            return total

    def confirmar(self):
        """Confirma una reserva pendiente."""

        if self.estado != EstadoReserva.PENDIENTE:
            raise OperacionNoPermitidaError(
                "Only pending reservations can be confirmed."
            )

        self.servicio.validar_disponibilidad()

        costo = self.calcular_costo()

        self.servicio.cambiar_disponibilidad(False)

        self.__costo = costo
        self.__estado = EstadoReserva.CONFIRMADA

        logger.info(
            "Reservation %s confirmed. Total: %s",
            self.identificacion,
            self.costo
        )

        return self.costo

    def cancelar(self):
        """Cancela una reserva y libera el servicio."""

        if self.estado == EstadoReserva.CANCELADA:
            raise OperacionNoPermitidaError(
                "The reservation is already cancelled."
            )

        if self.estado == EstadoReserva.CONFIRMADA:
            self.servicio.cambiar_disponibilidad(True)

        self.__estado = EstadoReserva.CANCELADA

        logger.info(
            "Reservation %s cancelled.",
            self.identificacion
        )

        return True

    def procesar(self, operacion="confirmar"):
        """Procesa operaciones con manejo de excepciones."""

        try:
            if operacion == "confirmar":
                resultado = self.confirmar()

            elif operacion == "cancelar":
                resultado = self.cancelar()

            else:
                raise OperacionNoPermitidaError(
                    "Unknown reservation operation."
                )

        except ServicioNoDisponibleError:
            logger.exception(
                "Service unavailable for reservation %s.",
                self.identificacion
            )
            raise

        except SistemaError:
            logger.exception(
                "Reservation %s processing failed.",
                self.identificacion
            )
            raise

        except Exception as error:
            logger.exception(
                "Unexpected reservation error."
            )

            raise ReservaInvalidaError(
                "Unexpected reservation processing error."
            ) from error

        else:
            logger.info(
                "Reservation %s processed successfully.",
                self.identificacion
            )

            return resultado

        finally:
            logger.info(
                "Processing finished for reservation %s.",
                self.identificacion
            )

    def mostrar_informacion(self):
        """Retorna la información completa de la reserva."""

        fecha_formateada = self.fecha.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        return (
            f"Reservation ID: {self.identificacion} | "
            f"Customer ID: {self.cliente.identificacion} | "
            f"Service: {self.servicio.nombre} | "
            f"Duration: {self.duracion} hours | "
            f"Tax: {self.impuesto}% | "
            f"Discount: {self.descuento}% | "
            f"Total: COP {self.costo:,.2f} | "
            f"Status: {self.estado.value} | "
            f"Date: {fecha_formateada}"
        )

    def __str__(self):
        return self.mostrar_informacion()
