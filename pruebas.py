
"""
Software FJ - Sistema Integral de Gestion
Modulo de pruebas funcionales.

Universidad Nacional Abierta y a Distancia
Programa: Ingenieria de Sistemas
Curso: Programacion - 213023
Grupo: 28
"""

from decimal import Decimal

from sistema import SistemaGestion
from servicios import ReservaSala, AlquilerEquipo, Asesoria
from reservas import EstadoReserva


class PruebasSistema:
    """Ejecuta pruebas funcionales del sistema."""

    def __init__(self):
        self.sistema = SistemaGestion()
        self.total = 0
        self.aprobadas = 0
        self.fallidas = 0

    def ejecutar(
        self,
        descripcion,
        operacion,
        esperado,
        *args,
        verificar=None,
        **kwargs
    ):
        """Ejecuta y verifica una operacion."""

        self.total += 1

        print("\n" + "-" * 65)
        print(f"TEST {self.total:02d}: {descripcion}")
        print("-" * 65)

        exito, resultado = self.sistema.ejecutar_operacion(
            operacion,
            *args,
            **kwargs
        )

        correcta = exito == esperado

        if correcta and exito and verificar is not None:
            try:
                correcta = bool(verificar(resultado))
            except Exception:
                correcta = False

        print(
            "Expected:",
            "Success" if esperado else "Controlled error"
        )

        print(
            "Obtained:",
            "Success" if exito else "Controlled error"
        )

        if correcta:
            self.aprobadas += 1
            print("RESULT: PASSED")
        else:
            self.fallidas += 1
            print("RESULT: FAILED")

        print(f"Details: {resultado}")

        return exito, resultado

    def ejecutar_todas(self):

        s = self.sistema

        print("=" * 65)
        print("SOFTWARE FJ")
        print("FUNCTIONAL TESTING MODULE")
        print("UNAD - PROGRAMMING - GROUP 28")
        print("=" * 65)

        # ==================================
        # CUSTOMER TESTS
        # ==================================

        self.ejecutar(
            "Register valid customer",
            s.registrar_cliente,
            True,
            "1001",
            "Carlos Martinez",
            "carlos@example.com",
            "3001234567"
        )

        self.ejecutar(
            "Register second valid customer",
            s.registrar_cliente,
            True,
            "1002",
            "Laura Gomez",
            "laura@example.com",
            "3019876543"
        )

        self.ejecutar(
            "Register customer with invalid email",
            s.registrar_cliente,
            False,
            "1003",
            "Pedro Lopez",
            "invalid-email",
            "3004567890"
        )

        self.ejecutar(
            "Register duplicate customer",
            s.registrar_cliente,
            False,
            "1001",
            "Carlos Martinez",
            "carlos@example.com",
            "3001234567"
        )

        self.ejecutar(
            "Register customer without name",
            s.registrar_cliente,
            False,
            "1004",
            "",
            "test@example.com",
            "3001234567"
        )

        # ==================================
        # SERVICE TESTS
        # ==================================

        self.ejecutar(
            "Create room reservation service",
            s.crear_servicio,
            True,
            ReservaSala,
            "S001",
            "Conference Room",
            50000,
            20
        )

        self.ejecutar(
            "Create equipment rental service",
            s.crear_servicio,
            True,
            AlquilerEquipo,
            "S002",
            "Projector Rental",
            30000,
            "Projector"
        )

        self.ejecutar(
            "Create consulting service",
            s.crear_servicio,
            True,
            Asesoria,
            "S003",
            "Technology Consulting",
            80000,
            "Software Development"
        )

        self.ejecutar(
            "Create service with negative rate",
            s.crear_servicio,
            False,
            ReservaSala,
            "S004",
            "Invalid Room",
            -50000,
            20
        )

        self.ejecutar(
            "Create duplicate service",
            s.crear_servicio,
            False,
            ReservaSala,
            "S001",
            "Duplicate Room",
            50000,
            20
        )

        # ==================================
        # RESERVATION TESTS
        # ==================================

        self.ejecutar(
            "Create valid reservation",
            s.crear_reserva,
            True,
            "R001",
            "1001",
            "S001",
            2,
            verificar=lambda r:
                r.estado == EstadoReserva.PENDIENTE
        )

        self.ejecutar(
            "Confirm valid reservation",
            s.confirmar_reserva,
            True,
            "R001",
            verificar=lambda total:
                total > 0
        )

        self.ejecutar(
            "Create reservation with invalid duration",
            s.crear_reserva,
            False,
            "R002",
            "1001",
            "S002",
            -3
        )

        self.ejecutar(
            "Create reservation for unknown customer",
            s.crear_reserva,
            False,
            "R003",
            "9999",
            "S002",
            2
        )

        self.ejecutar(
            "Create reservation for unknown service",
            s.crear_reserva,
            False,
            "R004",
            "1001",
            "S999",
            2
        )

        self.ejecutar(
            "Confirm an already confirmed reservation",
            s.confirmar_reserva,
            False,
            "R001"
        )

        # Comprueba la disponibilidad del servicio.

        self.ejecutar(
            "Create second pending room reservation",
            s.crear_reserva,
            True,
            "R005",
            "1002",
            "S001",
            2
        )

        self.ejecutar(
            "Confirm reservation for unavailable service",
            s.confirmar_reserva,
            False,
            "R005"
        )

        self.ejecutar(
            "Cancel confirmed reservation",
            s.cancelar_reserva,
            True,
            "R001"
        )

        self.ejecutar(
            "Cancel an already cancelled reservation",
            s.cancelar_reserva,
            False,
            "R001"
        )

        self.ejecutar(
            "Confirm reservation after releasing service",
            s.confirmar_reserva,
            True,
            "R005"
        )

        # ==================================
        # METHOD OVERLOADING TESTS
        # ==================================

        self.ejecutar(
            "Calculate basic service cost",
            s.calcular_costo_servicio,
            True,
            "S002",
            2,
            verificar=lambda total:
                isinstance(total, Decimal) and total > 0
        )

        self.ejecutar(
            "Calculate service cost with tax",
            s.calcular_costo_servicio,
            True,
            "S002",
            2,
            19
        )

        self.ejecutar(
            "Calculate service cost with tax and discount",
            s.calcular_costo_servicio,
            True,
            "S003",
            2,
            19,
            10
        )

        self.ejecutar(
            "Calculate cost with invalid discount",
            s.calcular_costo_servicio,
            False,
            "S003",
            2,
            19,
            150
        )

        # ==================================
        # SYSTEM CONTINUITY TESTS
        # ==================================

        self.ejecutar(
            "Create reservation after multiple errors",
            s.crear_reserva,
            True,
            "R006",
            "1002",
            "S003",
            2,
            19,
            10
        )

        self.ejecutar(
            "Confirm consulting reservation",
            s.confirmar_reserva,
            True,
            "R006"
        )

        self.ejecutar(
            "Retrieve system statistics",
            s.obtener_estadisticas,
            True,
            verificar=lambda datos:
                datos["customers"] == 2
                and datos["services"] == 3
                and datos["reservations"] == 3
                and datos["confirmed"] == 2
                and datos["cancelled"] == 1
                and datos["pending"] == 0
        )

        self.ejecutar(
            "Verify event and error log",
            s.consultar_logs,
            True,
            verificar=lambda contenido:
                "ERROR" in contenido
                and "INFO" in contenido
        )

        self.mostrar_resultados()

        s.cerrar_sistema()

        return self.fallidas == 0

    def mostrar_resultados(self):

        porcentaje = (
            self.aprobadas / self.total * 100
            if self.total else 0
        )

        print("\n" + "=" * 65)
        print("FINAL TEST REPORT")
        print("=" * 65)

        print(f"Total tests: {self.total}")
        print(f"Passed tests: {self.aprobadas}")
        print(f"Failed tests: {self.fallidas}")
        print(f"Success rate: {porcentaje:.2f}%")

        print("\nSYSTEM STATISTICS")
        print("-" * 65)

        estadisticas = self.sistema.obtener_estadisticas()

        for clave, valor in estadisticas.items():
            print(f"{clave.capitalize()}: {valor}")

        print("\nPOLYMORPHIC SERVICE DESCRIPTIONS")
        print("-" * 65)

        for servicio in self.sistema.servicios:
            print(servicio.descripcion())

        print("\nLOG FILE: logs/sistema.log")

        if self.fallidas == 0:
            print("SYSTEM STATUS: ALL TESTS PASSED")
        else:
            print("SYSTEM STATUS: REVIEW REQUIRED")

        print("=" * 65)


if __name__ == "__main__":
    pruebas = PruebasSistema()
    resultado = pruebas.ejecutar_todas()
    raise SystemExit(0 if resultado else 1)
