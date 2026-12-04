
"""
Software FJ - Sistema Integral de Gestión
Módulo de entidades y clientes.
"""

from abc import ABC, abstractmethod
import re

from excepciones import (
    DatosInvalidosError,
    CampoObligatorioError
)


class Entidad(ABC):
    """Clase abstracta para las entidades del sistema."""

    def __init__(self, identificacion):
        if identificacion is None:
            raise CampoObligatorioError(
                "Identification is required."
            )

        identificacion = str(identificacion).strip()

        if not identificacion:
            raise CampoObligatorioError(
                "Identification is required."
            )

        self.__identificacion = identificacion

    @property
    def identificacion(self):
        return self.__identificacion

    @abstractmethod
    def mostrar_informacion(self):
        pass


class Cliente(Entidad):
    """Representa un cliente de Software FJ."""

    def __init__(self, identificacion, nombre, correo, telefono):
        super().__init__(identificacion)

        if not self.identificacion.isdigit():
            raise DatosInvalidosError(
                "Identification must contain only numbers."
            )

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise CampoObligatorioError(
                "Customer name is required."
            )

        valor = valor.strip()

        if len(valor) < 3:
            raise DatosInvalidosError(
                "Name must contain at least 3 characters."
            )

        if not all(
            c.isalpha() or c in " '-" for c in valor
        ):
            raise DatosInvalidosError(
                "Name contains invalid characters."
            )

        self.__nombre = valor

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise CampoObligatorioError(
                "Email is required."
            )

        valor = valor.strip().lower()

        patron = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        if not re.fullmatch(patron, valor):
            raise DatosInvalidosError(
                "Invalid email address."
            )

        self.__correo = valor

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        if valor is None or not str(valor).strip():
            raise CampoObligatorioError(
                "Phone number is required."
            )

        valor = str(valor).strip()

        try:
            if not re.fullmatch(r"[0-9]{7,15}", valor):
                raise ValueError("Invalid phone format.")

        except ValueError as error:
            raise DatosInvalidosError(
                "Phone number must contain 7 to 15 digits."
            ) from error

        else:
            self.__telefono = valor

    def mostrar_informacion(self):
        return (
            f"ID: {self.identificacion} | "
            f"Name: {self.nombre} | "
            f"Email: {self.correo} | "
            f"Phone: {self.telefono}"
        )

    def __str__(self):
        return self.mostrar_informacion()
