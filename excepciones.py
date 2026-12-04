
"""
Software FJ - Sistema Integral de Gestión
Módulo de excepciones personalizadas.
"""


class SistemaError(Exception):
    """Excepción base del sistema."""
    pass


class DatosInvalidosError(SistemaError):
    """Datos incorrectos o formatos inválidos."""
    pass


class CampoObligatorioError(DatosInvalidosError):
    """Campos obligatorios sin completar."""
    pass


class ClienteDuplicadoError(SistemaError):
    """El cliente ya se encuentra registrado."""
    pass


class ClienteNoEncontradoError(SistemaError):
    """El cliente solicitado no existe."""
    pass


class ServicioDuplicadoError(SistemaError):
    """El servicio ya se encuentra registrado."""
    pass


class ServicioNoEncontradoError(SistemaError):
    """El servicio solicitado no existe."""
    pass


class ServicioNoDisponibleError(SistemaError):
    """El servicio no está disponible."""
    pass


class ReservaInvalidaError(SistemaError):
    """La reserva contiene datos incorrectos."""
    pass


class ReservaNoEncontradaError(SistemaError):
    """La reserva solicitada no existe."""
    pass


class OperacionNoPermitidaError(SistemaError):
    """La operación no está permitida."""
    pass


class CalculoError(SistemaError):
    """Error durante el cálculo de costos."""
    pass
