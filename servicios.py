
"""
Software FJ - Sistema Integral de Gestión
Módulo de servicios especializados.
"""

from abc import abstractmethod
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from entidades import Entidad

from excepciones import (
    DatosInvalidosError,
    CampoObligatorioError,
    ServicioNoDisponibleError,
    CalculoError
)


def validar_numero(valor, campo, minimo=0, maximo=None):
    """Valida valores numéricos y encadena excepciones."""

    try:
        numero = Decimal(str(valor))

        if not numero.is_finite():
            raise ValueError("Non-finite number.")

        if numero < minimo:
            raise ValueError("Value below minimum.")

        if maximo is not None and numero > maximo:
            raise ValueError("Value above maximum.")

    except (InvalidOperation, ValueError, TypeError) as error:
        raise DatosInvalidosError(
            f"Invalid value for {campo}."
        ) from error

    else:
        return numero


class Servicio(Entidad):
    """Clase abstracta para los servicios de Software FJ."""

    def __init__(self, identificacion, nombre, tarifa):
        super().__init__(identificacion)

        if not isinstance(nombre, str) or not nombre.strip():
            raise CampoObligatorioError(
                "Service name is required."
            )

        self.__nombre = nombre.strip()
        self.__tarifa = validar_numero(
            tarifa, "hourly rate", Decimal("0.01")
        )
        self.__disponible = True

    @property
    def nombre(self):
        return self.__nombre

    @property
    def tarifa(self):
        return self.__tarifa

    @property
    def disponible(self):
        return self.__disponible

    def cambiar_disponibilidad(self, estado):
        if not isinstance(estado, bool):
            raise DatosInvalidosError(
                "Availability must be a boolean value."
            )

        self.__disponible = estado

    def validar_disponibilidad(self):
        if not self.disponible:
            raise ServicioNoDisponibleError(
                f"Service {self.nombre} is unavailable."
            )

    @abstractmethod
    def descripcion(self):
        pass

    @abstractmethod
    def validar_parametros(self, duracion):
        pass

    @abstractmethod
    def calcular_costo(
        self, duracion, impuesto=0, descuento=0
    ):
        pass

    def _calcular_total(
        self, subtotal, impuesto=0, descuento=0
    ):
        """Aplica descuentos e impuestos al subtotal."""

        try:
            subtotal = validar_numero(
                subtotal, "subtotal"
            )

            impuesto = validar_numero(
                impuesto, "tax", 0, 100
            )

            descuento = validar_numero(
                descuento, "discount", 0, 100
            )

            total = subtotal * (
                1 - descuento / 100
            )

            total *= 1 + impuesto / 100

            return total.quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

        except (DatosInvalidosError, ArithmeticError) as error:
            raise CalculoError(
                "Unable to calculate service cost."
            ) from error

    def mostrar_informacion(self):
        estado = (
            "Available" if self.disponible
            else "Unavailable"
        )

        return (
            f"ID: {self.identificacion} | "
            f"{self.descripcion()} | "
            f"Rate: COP {self.tarifa:,.2f} | "
            f"Status: {estado}"
        )


class ReservaSala(Servicio):
    """Servicio especializado de reserva de salas."""

    def __init__(
        self, identificacion, nombre, tarifa, capacidad
    ):
        super().__init__(
            identificacion, nombre, tarifa
        )

        capacidad = validar_numero(
            capacidad, "room capacity", 1, 500
        )

        if capacidad != capacidad.to_integral_value():
            raise DatosInvalidosError(
                "Room capacity must be an integer."
            )

        self.__capacidad = int(capacidad)

    @property
    def capacidad(self):
        return self.__capacidad

    def descripcion(self):
        return (
            f"Room booking: {self.nombre} | "
            f"Capacity: {self.capacidad} people"
        )

    def validar_parametros(self, duracion):
        return validar_numero(
            duracion, "room booking duration", 1, 12
        )

    def calcular_costo(
        self, duracion, impuesto=0, descuento=0
    ):
        horas = self.validar_parametros(duracion)

        subtotal = self.tarifa * horas

        return self._calcular_total(
            subtotal, impuesto, descuento
        )


class AlquilerEquipo(Servicio):
    """Servicio especializado de alquiler de equipos."""

    def __init__(
        self, identificacion, nombre, tarifa, tipo_equipo
    ):
        super().__init__(
            identificacion, nombre, tarifa
        )

        if (
            not isinstance(tipo_equipo, str)
            or not tipo_equipo.strip()
        ):
            raise CampoObligatorioError(
                "Equipment type is required."
            )

        self.__tipo_equipo = tipo_equipo.strip()

    @property
    def tipo_equipo(self):
        return self.__tipo_equipo

    def descripcion(self):
        return (
            f"Equipment rental: {self.nombre} | "
            f"Type: {self.tipo_equipo}"
        )

    def validar_parametros(self, duracion):
        return validar_numero(
            duracion, "equipment rental duration", 1, 72
        )

    def calcular_costo(
        self, duracion, impuesto=0, descuento=0
    ):
        horas = self.validar_parametros(duracion)

        # Cargo adicional del 5 % por mantenimiento.
        subtotal = (
            self.tarifa * horas * Decimal("1.05")
        )

        return self._calcular_total(
            subtotal, impuesto, descuento
        )


class Asesoria(Servicio):
    """Servicio especializado de asesoría profesional."""

    def __init__(
        self, identificacion, nombre, tarifa, especialidad
    ):
        super().__init__(
            identificacion, nombre, tarifa
        )

        if (
            not isinstance(especialidad, str)
            or not especialidad.strip()
        ):
            raise CampoObligatorioError(
                "Consulting specialty is required."
            )

        self.__especialidad = especialidad.strip()

    @property
    def especialidad(self):
        return self.__especialidad

    def descripcion(self):
        return (
            f"Consulting: {self.nombre} | "
            f"Specialty: {self.especialidad}"
        )

    def validar_parametros(self, duracion):
        return validar_numero(
            duracion, "consulting duration",
            Decimal("0.5"), 8
        )

    def calcular_costo(
        self, duracion, impuesto=0, descuento=0
    ):
        horas = self.validar_parametros(duracion)

        # Cargo fijo por preparación de la asesoría.
        subtotal = (
            self.tarifa * horas + Decimal("10000")
        )

        return self._calcular_total(
            subtotal, impuesto, descuento
        )
