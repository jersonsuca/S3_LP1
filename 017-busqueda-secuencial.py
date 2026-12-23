import tkinter as tk
from tkinter import messagebox
import random

# --- PALETA PASTEL & AESTHETIC ---
K_BG_MAIN = "#F5F3FF"        # Lavanda ultra claro (Fondo principal)
K_BG_CARD = "#FFFFFF"        # Blanco puro (Tarjetas)
K_BG_SOFT_BLUE = "#E0F2FE"   # Azul cielo pastel (Inputs y detalles)
K_BG_SOFT_PURPLE = "#EDE9FE" # Lila suave (Celdas)

K_PURPLE_PRIMARY = "#7C3AED" # Morado elegante
K_PURPLE_PASTEL = "#A78BFA"  # Lila pastel (Botones)
K_BLUE_PASTEL = "#38BDF8"    # Azul celeste vibrante
K_PINK_PASTEL = "#F472B6"    # Rosa suave para acentos
K_MINT_SUCCESS = "#10B981"   # Verde esmeralda pastel (Encontrado)
K_YELLOW_SCAN = "#FBBF24"    # Ámbar suave (Evaluando)
K_CORAL_ERROR = "#F43F5E"    # Coral (No encontrado)

K_TEXT_DARK = "#1E1B4B"      # Azul/Morado oscuro muy legible
K_TEXT_MUTED = "#6B7280"     # Gris suave para subtítulos

class BotonPastel(tk.Canvas):
    """Botón personalizado con esquinas redondeadas estilo píldora."""
    def __init__(self, v_parent, text, v_bg_color, v_hover_color, command, width=130, height=36, v_fg_color="#FFFFFF"):
        super().__init__(v_parent, width=width, height=height, bg=v_parent["bg"], highlightthickness=0, cursor="hand2")
        self.command = command
        self.bg_color = v_bg_color
        self.hover_color = v_hover_color
        self.fg_color = v_fg_color
        self.text = text
        self.w = width
        self.h = height

        self.rect = self._dibujar_pildora(2, 2, width-2, height-2, radius=16, fill=v_bg_color)
        self.txt = self.create_text(width/2, height/2, text=text, fill=v_fg_color, font=("Segoe UI", 9, "bold"))

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _dibujar_pildora(self, v_x1, v_y1, v_x2, v_y2, radius=18, **v_kwargs):
        v_points = [
            v_x1+radius, v_y1, v_x1+radius, v_y1, v_x2-radius, v_y1, v_x2-radius, v_y1,
            v_x2, v_y1, v_x2, v_y1+radius, v_x2, v_y1+radius, v_x2, v_y2-radius,
            v_x2, v_y2-radius, v_x2, v_y2, v_x2-radius, v_y2, v_x2-radius, v_y2,
            v_x1+radius, v_y2, v_x1+radius, v_y2, v_x1, v_y2, v_x1, v_y2-radius,
            v_x1, v_y2-radius, v_x1, v_y1+radius, v_x1, v_y1+radius, v_x1, v_y1
        ]
        return self.create_polygon(v_points, smooth=True, **v_kwargs)

    def _on_enter(self, v_e):
        self.itemconfig(self.rect, fill=self.hover_color)

    def _on_leave(self, v_e):
        self.itemconfig(self.rect, fill=self.bg_color)

    def _on_click(self, v_e):
        if self.command:
            self.command()


class BuscadorPastelApp:
    def __init__(self, v_root):
        self.root = v_root
        self.root.title("✨ Buscador Secuencial — Estilo Pastel ✨")
        self.root.geometry("940x760")
        self.root.configure(bg=K_BG_MAIN)
        self.root.resizable(False, False)

        self.arreglo = []
        self.cajas_elementos = []
        self.historial_busquedas = []
        self.buscando = False

        self._construir_interfaz()

    def _construir_interfaz(self):
        # --- ENCABEZADO ---
        v_header = tk.Frame(self.root, bg=K_BG_MAIN)
        v_header.pack(fill="x", pady=(15, 5), padx=30)

        tk.Label(
            v_header, text="Visualizador de Búsqueda Lineal", 
            font=("Segoe UI", 18, "bold"), bg=K_BG_MAIN, fg=K_TEXT_DARK
        ).pack(side="left")

        # Asistente virtual de estado (sin nombres explícitos)
        self.lbl_estado_sistema = tk.Label(
            v_header, text="● Sistema listo para operar", 
            font=("Segoe UI", 10, "bold"), bg=K_BG_CARD, fg=K_PURPLE_PRIMARY,
            padx=12, pady=5, highlightbackground=K_PURPLE_PASTEL, highlightthickness=1
        )
        self.lbl_estado_sistema.pack(side="right")

        # --- PANEL 1: GESTIÓN DE DATOS Y ESTADÍSTICAS ---
        v_panel_datos = tk.Frame(self.root, bg=K_BG_CARD, highlightbackground=K_PURPLE_PASTEL, highlightthickness=1)
        v_panel_datos.pack(fill="x", padx=30, pady=6)

        tk.Label(
            v_panel_datos, text="1. Configuración del Arreglo (Clic en cualquier celda para eliminarla individualmente)", 
            font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_MUTED
        ).grid(row=0, column=0, columnspan=6, sticky="w", padx=15, pady=(8, 2))

        tk.Label(v_panel_datos, text="Valor:", font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_DARK).grid(row=1, column=0, padx=(15, 4), pady=8)

        self.entry_elemento = tk.Entry(
            v_panel_datos, font=("Segoe UI", 10, "bold"), width=7, justify="center",
            bg=K_BG_SOFT_BLUE, fg=K_TEXT_DARK, insertbackground=K_PURPLE_PRIMARY,
            relief="flat", highlightbackground=K_BLUE_PASTEL, highlightthickness=1
        )
        self.entry_elemento.grid(row=1, column=1, padx=4, pady=8, ipady=3)
        self.entry_elemento.bind("<Return>", lambda v_e: self.agregar_elemento())

        BotonPastel(v_panel_datos, "+ Agregar", K_PURPLE_PASTEL, "#8B5CF6", self.agregar_elemento, width=110).grid(row=1, column=2, padx=4)
        BotonPastel(v_panel_datos, "🎲 Aleatorio", K_BLUE_PASTEL, "#0284C7", self.generar_aleatorio, width=110).grid(row=1, column=3, padx=4)
        BotonPastel(v_panel_datos, "📊 Ordenar", "#6366F1", "#4F46E5", self.ordenar_arreglo, width=110).grid(row=1, column=4, padx=4)
        BotonPastel(v_panel_datos, "🗑️ Limpiar", K_PINK_PASTEL, "#EC4899", self.limpiar_arreglo, width=110).grid(row=1, column=5, padx=(4, 15))

        # Sub-panel de Estadísticas instantáneas (NUEVA FUNCIÓN 1)
        v_stats_frame = tk.Frame(v_panel_datos, bg=K_BG_SOFT_PURPLE, padx=10, pady=4)
        v_stats_frame.grid(row=2, column=0, columnspan=6, sticky="ew", padx=15, pady=(0, 8))
        
        self.lbl_stat_count = tk.Label(v_stats_frame, text="Elementos: 0", font=("Segoe UI", 8, "bold"), bg=K_BG_SOFT_PURPLE, fg=K_TEXT_DARK)
        self.lbl_stat_count.pack(side="left", padx=10)
        self.lbl_stat_min = tk.Label(v_stats_frame, text="Mínimo: -", font=("Segoe UI", 8, "bold"), bg=K_BG_SOFT_PURPLE, fg=K_TEXT_DARK)
        self.lbl_stat_min.pack(side="left", padx=10)
        self.lbl_stat_max = tk.Label(v_stats_frame, text="Máximo: -", font=("Segoe UI", 8, "bold"), bg=K_BG_SOFT_PURPLE, fg=K_TEXT_DARK)
        self.lbl_stat_max.pack(side="left", padx=10)
        self.lbl_stat_prom = tk.Label(v_stats_frame, text="Promedio: -", font=("Segoe UI", 8, "bold"), bg=K_BG_SOFT_PURPLE, fg=K_TEXT_DARK)
        self.lbl_stat_prom.pack(side="left", padx=10)

        # --- PANEL 2: VISUALIZACIÓN DEL ARREGLO ---
        v_panel_visual = tk.Frame(self.root, bg=K_BG_CARD, highlightbackground=K_BLUE_PASTEL, highlightthickness=1)
        v_panel_visual.pack(fill="x", padx=30, pady=6)

        tk.Label(
            v_panel_visual, text="2. Memoria Activa", 
            font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(8, 2))

        self.frame_arreglo = tk.Frame(v_panel_visual, bg=K_BG_CARD, height=105)
        self.frame_arreglo.pack(fill="x", padx=15, pady=8)
        self.frame_arreglo.pack_propagate(False)

        self._mostrar_placeholder_vacio()

        # --- PANEL 3: CONTROLES DE BÚSQUEDA ---
        v_panel_busqueda = tk.Frame(self.root, bg=K_BG_CARD, highlightbackground=K_PURPLE_PASTEL, highlightthickness=1)
        v_panel_busqueda.pack(fill="x", padx=30, pady=6)

        tk.Label(
            v_panel_busqueda, text="3. Ejecución de Búsqueda Secuencial", 
            font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_MUTED
        ).grid(row=0, column=0, columnspan=5, sticky="w", padx=15, pady=(8, 2))

        tk.Label(v_panel_busqueda, text="Valor a buscar:", font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_DARK).grid(row=1, column=0, padx=(15, 4), pady=10)

        self.entry_buscar = tk.Entry(
            v_panel_busqueda, font=("Segoe UI", 10, "bold"), width=7, justify="center",
            bg=K_BG_SOFT_BLUE, fg=K_TEXT_DARK, insertbackground=K_PURPLE_PRIMARY,
            relief="flat", highlightbackground=K_BLUE_PASTEL, highlightthickness=1
        )
        self.entry_buscar.grid(row=1, column=1, padx=4, pady=10, ipady=3)
        self.entry_buscar.bind("<Return>", lambda v_e: self.iniciar_busqueda())

        BotonPastel(v_panel_busqueda, "🚀 Iniciar Búsqueda", K_PURPLE_PRIMARY, "#6D28D9", self.iniciar_busqueda, width=150).grid(row=1, column=2, padx=10)

        tk.Label(v_panel_busqueda, text="Velocidad (ms):", font=("Segoe UI", 8, "bold"), bg=K_BG_CARD, fg=K_TEXT_MUTED).grid(row=1, column=3, padx=(15, 4))
        
        self.velocidad = tk.Scale(
            v_panel_busqueda, from_=800, to=100, orient="horizontal", showvalue=False,
            bg=K_BG_CARD, troughcolor=K_BG_SOFT_PURPLE, activebackground=K_PINK_PASTEL,
            highlightthickness=0, length=120
        )
        self.velocidad.set(400)
        self.velocidad.grid(row=1, column=4, padx=4)

        # --- PANEL 4: RESULTADOS Y MÉTRICAS (Similares a tu C++) ---
        v_panel_resultados = tk.Frame(self.root, bg=K_BG_CARD, highlightbackground=K_PINK_PASTEL, highlightthickness=1)
        v_panel_resultados.pack(fill="x", padx=30, pady=6)

        tk.Label(
            v_panel_resultados, text="4. Reporte y Métricas de Ejecución", 
            font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(8, 4))

        v_metrics_frame = tk.Frame(v_panel_resultados, bg=K_BG_CARD)
        v_metrics_frame.pack(fill="x", padx=12, pady=(0, 8))

        self.lbl_estado = self._crear_tarjeta_metrica(v_metrics_frame, "ESTADO", "En espera", K_TEXT_MUTED, K_BG_SOFT_PURPLE)
        self.lbl_indice = self._crear_tarjeta_metrica(v_metrics_frame, "ÍNDICE (i)", "-", K_PURPLE_PRIMARY, K_BG_SOFT_BLUE)
        self.lbl_iteracion = self._crear_tarjeta_metrica(v_metrics_frame, "ITERACIÓN", "0", "#0284C7", K_BG_SOFT_PURPLE)
        self.lbl_contenido = self._crear_tarjeta_metrica(v_metrics_frame, "CONTENIDO", "-", "#DB2777", K_BG_SOFT_BLUE)

        # --- PANEL 5: HISTORIAL DE BÚSQUEDAS (NUEVA FUNCIÓN 2) ---
        v_panel_historial = tk.Frame(self.root, bg=K_BG_CARD, highlightbackground=K_BLUE_PASTEL, highlightthickness=1)
        v_panel_historial.pack(fill="both", expand=True, padx=30, pady=(6, 15))

        tk.Label(
            v_panel_historial, text="5. Historial de Búsquedas Recientes", 
            font=("Segoe UI", 9, "bold"), bg=K_BG_CARD, fg=K_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(6, 2))

        # Listbox con scroll para ver el historial
        v_hist_container = tk.Frame(v_panel_historial, bg=K_BG_CARD)
        v_hist_container.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        self.listbox_historial = tk.Listbox(
            v_hist_container, font=("Consolas", 9), bg=K_BG_MAIN, fg=K_TEXT_DARK,
            relief="flat", highlightthickness=1, highlightbackground=K_BG_SOFT_PURPLE, height=4
        )
        self.listbox_historial.pack(side="left", fill="both", expand=True)

        v_scrollbar = tk.Scrollbar(v_hist_container, orient="vertical", command=self.listbox_historial.yview)
        v_scrollbar.pack(side="right", fill="y")
        self.listbox_historial.config(yscrollcommand=v_scrollbar.set)

    def _crear_tarjeta_metrica(self, v_parent, v_titulo, v_valor_inicial, v_color_valor, v_bg_tarjeta):
        v_card = tk.Frame(v_parent, bg=v_bg_tarjeta, padx=10, pady=8, highlightbackground="#E2E8F0", highlightthickness=1)
        v_card.pack(side="left", expand=True, fill="both", padx=4)
        
        tk.Label(v_card, text=v_titulo, font=("Segoe UI", 8, "bold"), bg=v_bg_tarjeta, fg=K_TEXT_MUTED).pack()
        v_lbl_val = tk.Label(v_card, text=v_valor_inicial, font=("Consolas", 11, "bold"), bg=v_bg_tarjeta, fg=v_color_valor)
        v_lbl_val.pack(pady=(3, 0))
        return v_lbl_val

    def _mostrar_placeholder_vacio(self):
        tk.Label(
            self.frame_arreglo, text="[ El arreglo está vacío. Agrega valores o genera un conjunto aleatorio ]", 
            font=("Consolas", 9), bg=K_BG_CARD, fg=K_TEXT_MUTED
        ).pack(expand=True)

    def actualizar_estadisticas(self):
        if not self.arreglo:
            self.lbl_stat_count.config(text="Elementos: 0")
            self.lbl_stat_min.config(text="Mínimo: -")
            self.lbl_stat_max.config(text="Máximo: -")
            self.lbl_stat_prom.config(text="Promedio: -")
        else:
            v_n = len(self.arreglo)
            self.lbl_stat_count.config(text=f"Elementos: {v_n}")
            self.lbl_stat_min.config(text=f"Mínimo: {min(self.arreglo)}")
            self.lbl_stat_max.config(text=f"Máximo: {max(self.arreglo)}")
            self.lbl_stat_prom.config(text=f"Promedio: {sum(self.arreglo)/v_n:.1f}")

    # --- LÓGICA DEL ARREGLO ---
    def agregar_elemento(self):
        if self.buscando: return
        v_val_str = self.entry_elemento.get().strip()
        if not v_val_str: return
        try:
            v_val = int(v_val_str)
            if len(self.arreglo) >= 15:
                messagebox.showwarning("Límite sugerido", "Se recomiendan máximo 15 elementos para una visualización fluida.")
                return
            self.arreglo.append(v_val)
            self.entry_elemento.delete(0, tk.END)
            self.dibujar_arreglo()
            self.actualizar_estadisticas()
            self.resetear_metricas()
        except ValueError:
            messagebox.showerror("Error de formato", "Ingrese un número entero válido.")

    def generar_aleatorio(self):
        if self.buscando: return
        v_cantidad = random.randint(8, 12)
        self.arreglo = [random.randint(1, 99) for _ in range(v_cantidad)]
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def ordenar_arreglo(self):
        if self.buscando or not self.arreglo: return
        self.arreglo.sort()
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def limpiar_arreglo(self):
        if self.buscando: return
        self.arreglo.clear()
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def eliminar_indice(self, v_idx):
        if self.buscando: return
        self.arreglo.pop(v_idx)
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def dibujar_arreglo(self):
        for v_widget in self.frame_arreglo.winfo_children():
            v_widget.destroy()
        self.cajas_elementos.clear()

        if not self.arreglo:
            self._mostrar_placeholder_vacio()
            return

        v_contenedor = tk.Frame(self.frame_arreglo, bg=K_BG_CARD)
        v_contenedor.pack(expand=True)

        for v_idx, v_num in enumerate(self.arreglo):
            v_bg_celda = K_BG_SOFT_PURPLE if v_idx % 2 == 0 else K_BG_SOFT_BLUE
            v_borde_celda = K_PURPLE_PASTEL if v_idx % 2 == 0 else K_BLUE_PASTEL

            v_celda = tk.Frame(v_contenedor, bg=v_bg_celda, highlightthickness=1, highlightbackground=v_borde_celda, cursor="hand2")
            v_celda.pack(side="left", padx=4)

            v_lbl_num = tk.Label(v_celda, text=str(v_num), font=("Consolas", 12, "bold"), bg=v_bg_celda, fg=K_TEXT_DARK, width=3, pady=6)
            v_lbl_num.pack()

            v_lbl_idx = tk.Label(v_celda, text=f"[{v_idx}]", font=("Consolas", 8, "bold"), bg="#FFFFFF", fg=K_TEXT_MUTED, width=5)
            v_lbl_idx.pack()

            v_celda.bind("<Button-1>", lambda v_e, i=v_idx: self.eliminar_indice(i))
            v_lbl_num.bind("<Button-1>", lambda v_e, i=v_idx: self.eliminar_indice(i))
            v_lbl_idx.bind("<Button-1>", lambda v_e, i=v_idx: self.eliminar_indice(i))

            self.cajas_elementos.append((v_celda, v_lbl_num, v_bg_celda, v_borde_celda))

    def resetear_metricas(self):
        self.lbl_estado.config(text="En espera", fg=K_TEXT_MUTED)
        self.lbl_indice.config(text="-")
        self.lbl_iteracion.config(text="0")
        self.lbl_contenido.config(text="-")

    # --- ALGORITMO DE BÚSQUEDA ---
    def iniciar_busqueda(self):
        if self.buscando: return
        if not self.arreglo:
            messagebox.showwarning("Arreglo vacío", "Agregue elementos antes de realizar una búsqueda.")
            return

        v_val_str = self.entry_buscar.get().strip()
        try:
            v_valor_buscado = int(v_val_str)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero válido para buscar.")
            return

        for v_celda, v_lbl_num, v_bg_orig, v_borde_orig in self.cajas_elementos:
            v_celda.config(highlightbackground=v_borde_orig, bg=v_bg_orig)
            v_lbl_num.config(bg=v_bg_orig, fg=K_TEXT_DARK)

        self.buscando = True
        self.lbl_estado.config(text="Buscando...", fg="#D97706")
        self.lbl_estado_sistema.config(text="● Ejecutando búsqueda lineal...", fg="#D97706")
        self._paso_busqueda(i=0, iteracion=0, valor=v_valor_buscado)

    def _paso_busqueda(self, i, iteracion, valor):
        if i >= len(self.arreglo):
            self.lbl_estado.config(text=f"No encontrado ({valor})", fg=K_CORAL_ERROR)
            self.lbl_estado_sistema.config(text="● Búsqueda finalizada: Sin coincidencias", fg=K_CORAL_ERROR)
            self.lbl_indice.config(text="-1")
            self.lbl_iteracion.config(text=str(iteracion))
            self.lbl_contenido.config(text="N/A")
            
            # Registrar en historial
            self.historial_busquedas.insert(0, f"Búsqueda: {valor} ➔ No encontrado (Pasos: {iteracion})")
            self.actualizar_historial_ui()
            self.buscando = False
            return

        iteracion += 1
        self.lbl_iteracion.config(text=str(iteracion))
        self.lbl_indice.config(text=str(i))
        self.lbl_contenido.config(text=f"arreglo[{i}] = {self.arreglo[i]}")

        v_celda_actual, v_lbl_actual, _, _ = self.cajas_elementos[i]
        v_celda_actual.config(highlightbackground=K_YELLOW_SCAN, bg="#FEF3C7")
        v_lbl_actual.config(bg="#FEF3C7", fg="#B45309")

        if self.arreglo[i] == valor:
            v_celda_actual.config(highlightbackground=K_MINT_SUCCESS, bg="#D1FAE5")
            v_lbl_actual.config(bg="#D1FAE5", fg="#047857")
            
            self.lbl_estado.config(text=f"¡Encontrado!", fg=K_MINT_SUCCESS)
            self.lbl_estado_sistema.config(text=f"● ¡Valor {valor} localizado en índice {i}!", fg=K_MINT_SUCCESS)
            
            # Registrar en historial
            self.historial_busquedas.insert(0, f"Búsqueda: {valor} ➔ Encontrado en índice [{i}] (Pasos: {iteracion})")
            self.actualizar_historial_ui()
            self.buscando = False
            return
        else:
            v_delay = self.velocidad.get()
            self.root.after(v_delay, lambda: self._desmarcar_y_continuar(i, iteracion, valor))

    def _desmarcar_y_continuar(self, i, iteracion, valor):
        v_celda_prev, v_lbl_prev, _, _ = self.cajas_elementos[i]
        v_celda_prev.config(highlightbackground="#CBD5E1", bg="#F8FAFC")
        v_lbl_prev.config(bg="#F8FAFC", fg="#94A3B8")

        self._paso_busqueda(i + 1, iteracion, valor)

    def actualizar_historial_ui(self):
        self.listbox_historial.delete(0, tk.END)
        for v_item in self.historial_busquedas:
            self.listbox_historial.insert(tk.END, v_item)

if __name__ == "__main__":
    v_root = tk.Tk()
    v_app = BuscadorPastelApp(v_root)
    v_root.mainloop()
