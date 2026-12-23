
import tkinter as tk
from tkinter import ttk

# PALETA DE COLORES
K_MORADO = "#8B5CF6"
K_MORADO_OSCURO = "#5B3A9E"
K_AZUL = "#60A5FA"
K_ROSA = "#F472B6"
K_FONDO = "#F5F0FF"
K_BLANCO = "#FFFFFF"
K_TEXTO = "#49376B"

class TorresHanoi:

    def __init__(self, v_ventana):
        self.ventana = v_ventana
        self.ventana.title("Torres de Hanoi")
        self.ventana.geometry("850x620")
        self.ventana.configure(bg=K_FONDO)
        self.ventana.resizable(False, False)

        self.discos = 3
        self.varillas = [[], [], []]
        self.movimientos = []
        self.paso = 0
        self.ejecutando = False

        self.crear_interfaz()
        self.iniciar_juego()

    def crear_interfaz(self):

        v_titulo = tk.Label(
            self.ventana,
            text="TORRES DE HANOI",
            font=("Arial", 24, "bold"),
            bg=K_FONDO,
            fg=K_MORADO_OSCURO
        )
        v_titulo.pack(pady=15)

        v_subtitulo = tk.Label(
            self.ventana,
            text="Resuelve el desafío paso a paso",
            font=("Arial", 11),
            bg=K_FONDO,
            fg=K_TEXTO
        )
        v_subtitulo.pack()

        # PANEL DE CONFIGURACION
        v_panel = tk.Frame(self.ventana, bg=K_FONDO)
        v_panel.pack(pady=15)

        tk.Label(
            v_panel,
            text="Cantidad de discos:",
            bg=K_FONDO,
            fg=K_TEXTO,
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=8)

        self.selector = tk.Spinbox(
            v_panel,
            from_=1,
            to=6,
            width=5,
            font=("Arial", 12),
            justify="center",
            command=self.iniciar_juego
        )
        self.selector.pack(side="left")

        # AREA DE DIBUJO
        self.canvas = tk.Canvas(
            self.ventana,
            width=790,
            height=330,
            bg=K_BLANCO,
            highlightthickness=2,
            highlightbackground="#DCCBFF"
        )
        self.canvas.pack(pady=10)

        # INFORMACION
        self.estado = tk.Label(
            self.ventana,
            text="Presiona INICIAR para comenzar",
            font=("Arial", 12, "bold"),
            bg=K_FONDO,
            fg=K_MORADO_OSCURO
        )
        self.estado.pack(pady=5)

        self.contador = tk.Label(
            self.ventana,
            text="Movimientos: 0",
            font=("Arial", 11),
            bg=K_FONDO,
            fg=K_TEXTO
        )
        self.contador.pack()

        # BOTONES
        v_botones = tk.Frame(self.ventana, bg=K_FONDO)
        v_botones.pack(pady=15)

        tk.Button(
            v_botones,
            text="▶ INICIAR",
            bg=K_MORADO,
            fg=K_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar
        ).pack(side="left", padx=8)

        tk.Button(
            v_botones,
            text="↻ REINICIAR",
            bg=K_AZUL,
            fg=K_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar_juego
        ).pack(side="left", padx=8)

        tk.Label(
            self.ventana,
            text="A: Origen       B: Auxiliar       C: Destino",
            bg=K_FONDO,
            fg=K_MORADO_OSCURO,
            font=("Arial", 10, "bold")
        ).pack(pady=5)

    # PREPARAR EL JUEGO
    def iniciar_juego(self):

        if self.ejecutando:
            self.ventana.after_cancel(self.temporizador)
            self.ejecutando = False

        self.discos = int(self.selector.get())
        self.varillas = [list(range(self.discos, 0, -1)), [], []]
        self.movimientos = []
        self.paso = 0

        self.dibujar()

        self.estado.config(text="Listo para comenzar")
        self.contador.config(text="Movimientos: 0")

    # ALGORITMO RECURSIVO
    def hanoi(self, v_n, v_origen, v_auxiliar, v_destino):

        if v_n == 1:
            self.movimientos.append((v_origen, v_destino))

        else:
            self.hanoi(v_n - 1, v_origen, v_destino, v_auxiliar)

            self.movimientos.append((v_origen, v_destino))

            self.hanoi(v_n - 1, v_auxiliar, v_origen, v_destino)

    # INICIAR LA RESOLUCION
    def iniciar(self):

        if self.ejecutando:
            return

        self.iniciar_juego()

        self.hanoi(
            self.discos,
            0,
            1,
            2
        )

        self.ejecutando = True
        self.estado.config(text="Resolviendo las torres...")
        self.animar()

    # ANIMACION DE MOVIMIENTOS
    def animar(self):

        if self.paso < len(self.movimientos):

            v_origen, v_destino = self.movimientos[self.paso]

            v_disco = self.varillas[v_origen].pop()
            self.varillas[v_destino].append(v_disco)

            self.paso += 1

            self.dibujar()

            self.contador.config(
                text=f"Movimientos: {self.paso} / {len(self.movimientos)}"
            )

            self.estado.config(
                text=f"Disco {v_disco}: {chr(65+v_origen)} → {chr(65+v_destino)}"
            )

            self.temporizador = self.ventana.after(
                650, self.animar
            )

        else:
            self.ejecutando = False
            self.estado.config(
                text="¡Desafío completado!"
            )

    # DIBUJAR LAS TORRES Y LOS DISCOS
    def dibujar(self):

        self.canvas.delete("all")

        v_posiciones = [150, 395, 640]
        v_base = 275

        v_colores = [
            K_MORADO,
            K_AZUL,
            K_ROSA,
            "#A78BFA",
            "#38BDF8",
            "#F9A8D4"
        ]

        # BASE Y VARILLAS
        for v_i, v_x in enumerate(v_posiciones):

            self.canvas.create_line(
                v_x - 95, v_base,
                v_x + 95, v_base,
                fill=K_MORADO_OSCURO,
                width=5
            )

            self.canvas.create_line(
                v_x, 65,
                v_x, v_base,
                fill="#C4B5FD",
                width=7
            )

            self.canvas.create_text(
                v_x, 300,
                text=chr(65 + v_i),
                fill=K_MORADO_OSCURO,
                font=("Arial", 15, "bold")
            )

        # DIBUJAR DISCOS
        for v_i, v_varilla in enumerate(self.varillas):

            v_x = v_posiciones[v_i]

            for v_nivel, v_disco in enumerate(v_varilla):

                v_ancho = 35 + v_disco * 22
                v_y = v_base - (v_nivel + 1) * 24

                v_color = v_colores[(v_disco - 1) % len(v_colores)]

                self.canvas.create_rectangle(
                    v_x - v_ancho // 2,
                    v_y - 10,
                    v_x + v_ancho // 2,
                    v_y + 10,
                    fill=v_color,
                    outline=K_BLANCO,
                    width=2
                )

                self.canvas.create_text(
                    v_x, v_y,
                    text=str(v_disco),
                    fill=K_BLANCO,
                    font=("Arial", 10, "bold")
                )


# EJECUCION DEL PROGRAMA
if __name__ == "__main__":

    v_ventana = tk.Tk()
    v_aplicacion = TorresHanoi(v_ventana)
    v_ventana.mainloop()
