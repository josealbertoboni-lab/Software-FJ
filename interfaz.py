
"""
Software FJ - Integrated Management System
Graphical User Interface
UNAD - Programming 213023 - Group 28
"""

import tkinter as tk
from tkinter import ttk, messagebox

from sistema import SistemaGestion
from servicios import ReservaSala, AlquilerEquipo, Asesoria


class InterfazSoftwareFJ:

    NAVY = "#142b49"
    BLUE = "#2563eb"
    BACKGROUND = "#f1f5f9"
    WHITE = "#ffffff"
    TEXT = "#1e293b"

    def __init__(self, root):

        self.root = root
        self.sistema = SistemaGestion()

        self.root.title(
            "Software FJ | Integrated Management System"
        )

        self.root.geometry("1250x780")
        self.root.minsize(1000, 650)
        self.root.configure(bg=self.BACKGROUND)

        self.root.protocol(
            "WM_DELETE_WINDOW", self.cerrar
        )

        self.configurar_estilos()
        self.crear_estructura()
        self.dashboard()

    def configurar_estilos(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=self.WHITE,
            foreground=self.TEXT,
            rowheight=32,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=self.NAVY,
            foreground=self.WHITE,
            font=("Segoe UI", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=8
        )

        style.configure(
            "TEntry",
            padding=6
        )

    def crear_estructura(self):

        header = tk.Frame(
            self.root,
            bg=self.NAVY,
            height=95
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="SOFTWARE FJ",
            font=("Segoe UI", 25, "bold"),
            bg=self.NAVY,
            fg=self.WHITE
        ).pack(anchor="w", padx=25, pady=(12, 0))

        tk.Label(
            header,
            text="Integrated Management System",
            font=("Segoe UI", 11),
            bg=self.NAVY,
            fg="#cbd5e1"
        ).pack(anchor="w", padx=27)

        body = tk.Frame(
            self.root,
            bg=self.BACKGROUND
        )

        body.pack(fill="both", expand=True)

        sidebar = tk.Frame(
            body,
            bg="#203c5c",
            width=210
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="MAIN MENU",
            font=("Segoe UI", 10, "bold"),
            bg="#203c5c",
            fg="#94a3b8"
        ).pack(pady=20)

        opciones = [
            ("Dashboard", self.dashboard),
            ("Customers", self.clientes),
            ("Services", self.servicios),
            ("Reservations", self.reservas),
            ("System Logs", self.logs),
            ("Exit", self.cerrar)
        ]

        for texto, comando in opciones:

            tk.Button(
                sidebar,
                text=texto,
                command=comando,
                bg="#203c5c",
                fg=self.WHITE,
                activebackground=self.BLUE,
                activeforeground=self.WHITE,
                font=("Segoe UI", 12),
                relief="flat",
                anchor="w",
                padx=25,
                pady=14,
                cursor="hand2"
            ).pack(fill="x")

        self.contenido = tk.Frame(
            body,
            bg=self.BACKGROUND
        )

        self.contenido.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        tk.Label(
            self.root,
            text=(
                "Software FJ | UNAD | Programming 213023 "
                "| Group 28 | In-memory system"
            ),
            bg=self.NAVY,
            fg=self.WHITE,
            font=("Segoe UI", 9),
            pady=7
        ).pack(fill="x", side="bottom")

    def limpiar(self, titulo):

        for widget in self.contenido.winfo_children():
            widget.destroy()

        tk.Label(
            self.contenido,
            text=titulo,
            font=("Segoe UI", 23, "bold"),
            bg=self.BACKGROUND,
            fg=self.TEXT
        ).pack(anchor="w", pady=(0, 20))

    def ejecutar(self, operacion, *args):

        exito, resultado = (
            self.sistema.ejecutar_operacion(
                operacion, *args
            )
        )

        if exito:

            messagebox.showinfo(
                "Software FJ",
                f"Operation completed successfully.\n\n"
                f"{resultado}"
            )

        else:

            messagebox.showerror(
                "Controlled Error",
                str(resultado)
            )

        return exito, resultado

    def formulario(self, campos):

        frame = tk.Frame(
            self.contenido,
            bg=self.WHITE,
            padx=18,
            pady=15
        )

        frame.pack(fill="x", pady=(0, 15))

        entradas = {}

        for i, campo in enumerate(campos):

            fila = i // 3
            columna = i % 3

            tk.Label(
                frame,
                text=campo,
                bg=self.WHITE,
                fg=self.TEXT,
                font=("Segoe UI", 10)
            ).grid(
                row=fila * 2,
                column=columna,
                sticky="w",
                padx=8,
                pady=(8, 3)
            )

            entrada = ttk.Entry(frame)

            entrada.grid(
                row=fila * 2 + 1,
                column=columna,
                sticky="ew",
                padx=8,
                pady=(0, 8)
            )

            frame.columnconfigure(
                columna, weight=1
            )

            entradas[campo] = entrada

        return frame, entradas

    def tabla(self, columnas, filas):

        contenedor = tk.Frame(
            self.contenido,
            bg=self.WHITE
        )

        contenedor.pack(
            fill="both", expand=True
        )

        tabla = ttk.Treeview(
            contenedor,
            columns=columnas,
            show="headings"
        )

        scroll = ttk.Scrollbar(
            contenedor,
            orient="vertical",
            command=tabla.yview
        )

        tabla.configure(
            yscrollcommand=scroll.set
        )

        scroll.pack(side="right", fill="y")
        tabla.pack(fill="both", expand=True)

        for columna in columnas:

            tabla.heading(
                columna, text=columna
            )

            tabla.column(
                columna,
                anchor="center",
                width=130
            )

        for fila in filas:
            tabla.insert("", "end", values=fila)

        return tabla

    def dashboard(self):

        self.limpiar("Management Dashboard")

        datos = self.sistema.obtener_estadisticas()

        panel = tk.Frame(
            self.contenido,
            bg=self.BACKGROUND
        )

        panel.pack(fill="x")

        indicadores = [
            ("Customers", datos["customers"], "#2563eb"),
            ("Services", datos["services"], "#0891b2"),
            ("Reservations", datos["reservations"], "#7c3aed"),
            ("Confirmed", datos["confirmed"], "#16a34a"),
            ("Cancelled", datos["cancelled"], "#dc2626"),
            ("Pending", datos["pending"], "#d97706"),
            (
                "Revenue (COP)",
                f"${datos['revenue']:,.2f}",
                "#059669"
            )
        ]

        for i, (nombre, valor, color) in enumerate(
            indicadores
        ):

            tarjeta = tk.Frame(
                panel,
                bg=self.WHITE,
                padx=18,
                pady=20,
                highlightbackground="#dbe2ea",
                highlightthickness=1
            )

            tarjeta.grid(
                row=i // 3,
                column=i % 3,
                padx=7,
                pady=7,
                sticky="nsew"
            )

            panel.columnconfigure(
                i % 3, weight=1
            )

            tk.Label(
                tarjeta,
                text=nombre,
                bg=self.WHITE,
                fg=self.TEXT,
                font=("Segoe UI", 11)
            ).pack(anchor="w")

            tk.Label(
                tarjeta,
                text=str(valor),
                bg=self.WHITE,
                fg=color,
                font=("Segoe UI", 25, "bold")
            ).pack(anchor="w", pady=5)

        tk.Label(
            self.contenido,
            text="System Status",
            bg=self.BACKGROUND,
            fg=self.TEXT,
            font=("Segoe UI", 16, "bold")
        ).pack(anchor="w", pady=(25, 10))

        tk.Label(
            self.contenido,
            text=(
                "ONLINE\n\n"
                "Customer management: Ready\n"
                "Service management: Ready\n"
                "Reservation management: Ready\n"
                "Exception handling: Enabled\n"
                "Event logging: Enabled\n"
                "Database: Not required"
            ),
            justify="left",
            anchor="w",
            bg=self.WHITE,
            fg="#15803d",
            font=("Segoe UI", 12),
            padx=20,
            pady=20
        ).pack(fill="x")

    def clientes(self):

        self.limpiar("Customer Management")

        campos = [
            "Customer ID",
            "Full Name",
            "Email",
            "Phone"
        ]

        frame, entradas = self.formulario(campos)

        def registrar():

            valores = [
                entradas[c].get()
                for c in campos
            ]

            exito, _ = self.ejecutar(
                self.sistema.registrar_cliente,
                *valores
            )

            if exito:
                self.clientes()

        ttk.Button(
            frame,
            text="Register Customer",
            command=registrar
        ).grid(
            row=4,
            column=0,
            columnspan=3,
            sticky="ew",
            pady=10
        )

        filas = [
            (
                c.identificacion,
                c.nombre,
                c.correo,
                c.telefono
            )
            for c in self.sistema.clientes
        ]

        self.tabla(
            ("ID", "Name", "Email", "Phone"),
            filas
        )

    def servicios(self):

        self.limpiar("Service Management")

        campos = [
            "Service ID",
            "Service Name",
            "Hourly Rate",
            "Service Parameter"
        ]

        frame, entradas = self.formulario(campos)

        tk.Label(
            frame,
            text="Service Type",
            bg=self.WHITE
        ).grid(
            row=2, column=1, sticky="w", padx=8
        )

        tipo = ttk.Combobox(
            frame,
            values=[
                "Room Booking",
                "Equipment Rental",
                "Consulting"
            ],
            state="readonly"
        )

        tipo.current(0)

        tipo.grid(
            row=3,
            column=1,
            sticky="ew",
            padx=8
        )

        ayuda = tk.Label(
            frame,
            text="Parameter: room capacity",
            bg=self.WHITE,
            fg="#64748b"
        )

        ayuda.grid(
            row=4,
            column=0,
            columnspan=3,
            sticky="w",
            pady=5
        )

        def actualizar_ayuda(event=None):

            mensajes = {
                "Room Booking": "Room capacity",
                "Equipment Rental": "Equipment type",
                "Consulting": "Consulting specialty"
            }

            ayuda.config(
                text="Parameter: " + mensajes[tipo.get()]
            )

        tipo.bind(
            "<<ComboboxSelected>>",
            actualizar_ayuda
        )

        def crear():

            clases = {
                "Room Booking": ReservaSala,
                "Equipment Rental": AlquilerEquipo,
                "Consulting": Asesoria
            }

            def operacion():

                parametro = entradas[
                    "Service Parameter"
                ].get()

                if tipo.get() == "Room Booking":
                    parametro = int(parametro)

                return self.sistema.crear_servicio(
                    clases[tipo.get()],
                    entradas["Service ID"].get(),
                    entradas["Service Name"].get(),
                    entradas["Hourly Rate"].get(),
                    parametro
                )

            exito, _ = self.ejecutar(operacion)

            if exito:
                self.servicios()

        ttk.Button(
            frame,
            text="Create Service",
            command=crear
        ).grid(
            row=5,
            column=0,
            columnspan=3,
            sticky="ew",
            pady=10
        )

        filas = [
            (
                s.identificacion,
                s.nombre,
                f"${s.tarifa:,.2f}",
                "Available" if s.disponible else "Unavailable",
                s.descripcion()
            )
            for s in self.sistema.servicios
        ]

        self.tabla(
            ("ID", "Name", "Rate", "Status", "Description"),
            filas
        )

    def reservas(self):

        self.limpiar("Reservation Management")

        campos = [
            "Reservation ID",
            "Customer ID",
            "Service ID",
            "Duration (hours)",
            "Tax (%)",
            "Discount (%)"
        ]

        frame, entradas = self.formulario(campos)

        entradas["Tax (%)"].insert(0, "0")
        entradas["Discount (%)"].insert(0, "0")

        def crear():

            def operacion():

                return self.sistema.crear_reserva(
                    entradas["Reservation ID"].get(),
                    entradas["Customer ID"].get(),
                    entradas["Service ID"].get(),
                    float(entradas["Duration (hours)"].get()),
                    float(entradas["Tax (%)"].get()),
                    float(entradas["Discount (%)"].get())
                )

            exito, _ = self.ejecutar(operacion)

            if exito:
                self.reservas()

        ttk.Button(
            frame,
            text="Create Reservation",
            command=crear
        ).grid(
            row=4,
            column=0,
            columnspan=3,
            sticky="ew",
            pady=10
        )

        botones = tk.Frame(
            self.contenido,
            bg=self.BACKGROUND
        )

        botones.pack(fill="x", pady=(0, 10))

        filas = []

        for r in self.sistema.reservas:

            estado = getattr(
                r.estado, "value", r.estado
            )

            filas.append((
                r.identificacion,
                r.cliente.nombre,
                r.servicio.nombre,
                r.duracion,
                str(estado)
            ))

        tabla = self.tabla(
            ("ID", "Customer", "Service", "Hours", "Status"),
            filas
        )

        def cambiar_estado(operacion):

            seleccion = tabla.selection()

            if not seleccion:

                def error_seleccion():
                    raise ValueError(
                        "Select a reservation first."
                    )

                self.ejecutar(error_seleccion)
                return

            identificacion = tabla.item(
                seleccion[0], "values"
            )[0]

            exito, _ = self.ejecutar(
                operacion,
                identificacion
            )

            if exito:
                self.reservas()

        ttk.Button(
            botones,
            text="Confirm Reservation",
            command=lambda: cambiar_estado(
                self.sistema.confirmar_reserva
            )
        ).pack(side="left", padx=5)

        ttk.Button(
            botones,
            text="Cancel Reservation",
            command=lambda: cambiar_estado(
                self.sistema.cancelar_reserva
            )
        ).pack(side="left", padx=5)

    def logs(self):

        self.limpiar("System Event Logs")

        ttk.Button(
            self.contenido,
            text="Refresh Logs",
            command=self.logs
        ).pack(anchor="w", pady=(0, 10))

        texto = tk.Text(
            self.contenido,
            bg="#0f172a",
            fg="#d1fae5",
            font=("Consolas", 10),
            wrap="word",
            padx=15,
            pady=15
        )

        texto.pack(
            fill="both", expand=True
        )

        exito, contenido = (
            self.sistema.ejecutar_operacion(
                self.sistema.consultar_logs
            )
        )

        texto.insert("1.0", str(contenido))
        texto.configure(state="disabled")

    def cerrar(self):

        confirmar = messagebox.askyesno(
            "Exit Software FJ",
            "Are you sure you want to exit?\n\n"
            "Session data will not be saved."
        )

        if confirmar:

            try:
                self.sistema.cerrar_sistema()

            finally:
                self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()
    app = InterfazSoftwareFJ(root)
    root.mainloop()
