import tkinter as tk
from tkinter import messagebox, ttk

# --- Paleta de colores pastel femenina ---
K_BG_VENTANA = "#FFF0F5"
K_BG_CONTENEDOR = "#FFE4E1"
K_BG_PANEL = "#FFF9FB"
K_COLOR_TEXTO = "#4A154B"
K_COLOR_SUBTEXTO = "#8B4789"
K_COLOR_BOTON_G = "#FFB6C1"
K_COLOR_BOTON_L = "#E6E6FA"
K_GRADIENTE_BARRAS = [
    "#FFC0CB",
    "#FFB6C1",
    "#FF8093",
    "#FF69B4",
    "#FF1493",
    "#DB7093",
    "#C71585",
    "#BA55D3",
    "#9370DB",
    "#8A2BE2",
]


def fibo(v_n: int) -> int:
  """Definicion de la pizarra: si n <= 1 retorna n; sino fibo(n-1) + fibo(n-2)."""
  if v_n <= 1:
    return v_n
  return fibo(v_n - 1) + fibo(v_n - 2)


def construir_prueba_escritorio(v_n_objetivo: int) -> list[dict]:
  """Genera los pasos desde n = 0 hasta n = n_objetivo (para 10 llega hasta 55)."""
  filas = []
  for v_n in range(v_n_objetivo + 1):
    if v_n <= 1:
      v_condicion = "n <= 1 (Verdadero)"
      v_expresion = f"Return {v_n}"
      v_f_n1 = "-"
      v_f_n2 = "-"
      v_resultado = v_n
    else:
      v_val_n1 = fibo(v_n - 1)
      v_val_n2 = fibo(v_n - 2)
      v_condicion = "n <= 1 (Falso)"
      v_expresion = f"fibo({v_n-1}) + fibo({v_n-2}) = {v_val_n1} + {v_val_n2}"
      v_f_n1 = str(v_val_n1)
      v_f_n2 = str(v_val_n2)
      v_resultado = v_val_n1 + v_val_n2

    filas.append({
        "n": v_n,
        "condicion": v_condicion,
        "f_n1": v_f_n1,
        "f_n2": v_f_n2,
        "expresion": v_expresion,
        "resultado": v_resultado,
    })
  return filas


class AppFibonacciPizarra:

  def __init__(self, v_root: tk.Tk):
    self.root = v_root
    self.root.title("Fibonacci - Grafico Animado y Prueba de Escritorio")
    self.root.geometry("1160x660")
    self.root.minsize(1020, 600)
    self.root.configure(bg=K_BG_VENTANA)

    self.animando = False
    self.after_id = None

    self.configurar_estilos()
    self.crear_interfaz()

  def configurar_estilos(self):
    v_estilo = ttk.Style()
    v_estilo.theme_use("clam")

    v_estilo.configure(
        "Pastel.Treeview",
        background="#FFFFFF",
        foreground=K_COLOR_TEXTO,
        fieldbackground="#FFFFFF",
        rowheight=28,
        font=("Consolas", 9),
        bordercolor="#FFD1DC",
        lightcolor="#FFE4E1",
        darkcolor="#FFD1DC",
    )
    v_estilo.configure(
        "Pastel.Treeview.Heading",
        background="#FFD1DC",
        foreground=K_COLOR_TEXTO,
        font=("Century Gothic", 9, "bold"),
        relief="flat",
    )
    v_estilo.map(
        "Pastel.Treeview.Heading",
        background=[("active", "#FFB6C1")],
    )
    v_estilo.map(
        "Pastel.Treeview",
        background=[("selected", "#FCE4EC")],
        foreground=[("selected", K_COLOR_TEXTO)],
    )

  def crear_interfaz(self):
    # Encabezado superior con la regla de la pizarra
    v_encabezado = tk.Frame(self.root, bg=K_BG_VENTANA, padx=20, pady=8)
    v_encabezado.pack(fill=tk.X)

    tk.Label(
        v_encabezado,
        text="Sucesion de Fibonacci: fibo(0) = 0, fibo(1) = 1, fibo(n) = fibo(n-1) + fibo(n-2)",
        font=("Century Gothic", 14, "bold"),
        fg=K_COLOR_TEXTO,
        bg=K_BG_VENTANA,
    ).pack()

    tk.Label(
        v_encabezado,
        text="Regla: Si n <= 1 entonces Return n  |  En otro caso: Return fibo(n-1) + fibo(n-2)",
        font=("Consolas", 10),
        fg=K_COLOR_SUBTEXTO,
        bg=K_BG_VENTANA,
    ).pack(pady=(2, 0))

    # Barra de controles
    v_controles = tk.Frame(
        self.root, bg=K_BG_CONTENEDOR, bd=2, relief="groove", padx=16, pady=8
    )
    v_controles.pack(fill=tk.X, padx=20, pady=(0, 10))

    tk.Label(
        v_controles,
        text="Valor de N:",
        font=("Century Gothic", 10, "bold"),
        fg=K_COLOR_TEXTO,
        bg=K_BG_CONTENEDOR,
    ).pack(side=tk.LEFT, padx=(0, 6))

    self.entrada_n = tk.Entry(
        v_controles,
        width=7,
        font=("Segoe UI", 11, "bold"),
        justify="center",
        fg=K_COLOR_TEXTO,
        bg="#FFFFFF",
    )
    self.entrada_n.insert(0, "10")
    self.entrada_n.pack(side=tk.LEFT, padx=(0, 14))
    self.entrada_n.bind("<Return>", lambda _e: self.iniciar_visualizacion())

    tk.Button(
        v_controles,
        text="Generar",
        font=("Century Gothic", 10, "bold"),
        bg=K_COLOR_BOTON_G,
        fg=K_COLOR_TEXTO,
        activebackground="#FF69B4",
        activeforeground="#FFFFFF",
        cursor="hand2",
        padx=14,
        pady=3,
        bd=1,
        relief="raised",
        command=self.iniciar_visualizacion,
    ).pack(side=tk.LEFT, padx=(0, 8))

    tk.Button(
        v_controles,
        text="Limpiar",
        font=("Century Gothic", 10, "bold"),
        bg=K_COLOR_BOTON_L,
        fg=K_COLOR_TEXTO,
        activebackground="#D8BFD8",
        cursor="hand2",
        padx=12,
        pady=3,
        bd=1,
        relief="raised",
        command=self.limpiar,
    ).pack(side=tk.LEFT, padx=(0, 18))

    tk.Label(
        v_controles,
        text="Velocidad:",
        font=("Century Gothic", 10, "bold"),
        fg=K_COLOR_TEXTO,
        bg=K_BG_CONTENEDOR,
    ).pack(side=tk.LEFT, padx=(0, 6))

    self.escala_vel = tk.Scale(
        v_controles,
        from_=1,
        to=10,
        orient=tk.HORIZONTAL,
        length=120,
        showvalue=False,
        bg=K_BG_CONTENEDOR,
        fg=K_COLOR_TEXTO,
        highlightthickness=0,
        troughcolor="#FFF0F5",
        activebackground="#FF69B4",
    )
    self.escala_vel.set(6)
    self.escala_vel.pack(side=tk.LEFT)

    self.lbl_estado = tk.Label(
        v_controles,
        text="Listo",
        font=("Century Gothic", 10, "italic"),
        fg=K_COLOR_SUBTEXTO,
        bg=K_BG_CONTENEDOR,
    )
    self.lbl_estado.pack(side=tk.RIGHT)

    # Contenedor principal: izquierda barras, derecha prueba de escritorio
    v_area_principal = tk.Frame(self.root, bg=K_BG_VENTANA)
    v_area_principal.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 8))
    v_area_principal.columnconfigure(0, weight=5)
    v_area_principal.columnconfigure(1, weight=5)
    v_area_principal.rowconfigure(0, weight=1)

    # --- Panel Izquierdo: Grafico de Barras ---
    v_panel_barras = tk.Frame(
        v_area_principal,
        bg=K_BG_PANEL,
        bd=2,
        relief="ridge",
        highlightbackground="#FFD1DC",
    )
    v_panel_barras.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

    tk.Label(
        v_panel_barras,
        text="Grafico Animado de Barras",
        font=("Century Gothic", 11, "bold"),
        fg=K_COLOR_TEXTO,
        bg=K_BG_PANEL,
        pady=6,
    ).pack(fill=tk.X)

    self.canvas = tk.Canvas(
        v_panel_barras,
        bg="#FFF9FB",
        highlightthickness=0,
    )
    self.canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

    # --- Panel Derecho: Prueba de Escritorio ---
    v_panel_prueba = tk.Frame(
        v_area_principal,
        bg=K_BG_PANEL,
        bd=2,
        relief="ridge",
        highlightbackground="#FFD1DC",
    )
    v_panel_prueba.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

    tk.Label(
        v_panel_prueba,
        text="Prueba de Escritorio (Paso a Paso)",
        font=("Century Gothic", 11, "bold"),
        fg=K_COLOR_TEXTO,
        bg=K_BG_PANEL,
        pady=6,
    ).pack(fill=tk.X)

    self.lbl_paso_actual = tk.Label(
        v_panel_prueba,
        text="Esperando ejecucion...",
        font=("Consolas", 9, "bold"),
        fg="#C71585",
        bg="#FCE4EC",
        pady=6,
        wraplength=480,
    )
    self.lbl_paso_actual.pack(fill=tk.X, padx=10, pady=(0, 6))

    v_frame_tabla = tk.Frame(v_panel_prueba, bg=K_BG_PANEL)
    v_frame_tabla.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

    v_columnas = ("n", "f_n1", "f_n2", "expresion", "resultado")
    self.tabla = ttk.Treeview(
        v_frame_tabla,
        columns=v_columnas,
        show="headings",
        style="Pastel.Treeview",
        selectmode="none",
    )

    v_config_cols = {
        "n": ("n", 40, tk.CENTER),
        "f_n1": ("fibo(n-1)", 75, tk.CENTER),
        "f_n2": ("fibo(n-2)", 75, tk.CENTER),
        "expresion": ("Evaluacion", 185, tk.CENTER),
        "resultado": ("fibo(n)", 70, tk.CENTER),
    }

    for v_col, (v_titulo, ancho, v_ancla) in v_config_cols.items():
      self.tabla.heading(v_col, text=v_titulo)
      self.tabla.column(v_col, width=ancho, anchor=v_ancla, minwidth=38)

    v_barra_y = ttk.Scrollbar(
        v_frame_tabla, orient=tk.VERTICAL, command=self.tabla.yview
    )
    self.tabla.configure(yscrollcommand=v_barra_y.set)

    self.tabla.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    v_barra_y.pack(side=tk.RIGHT, fill=tk.Y)

    # Secuencia resultante en la parte inferior
    self.lbl_secuencia = tk.Label(
        self.root,
        text="Secuencia: --",
        font=("Consolas", 11, "italic"),
        fg="#8B008B",
        bg=K_BG_VENTANA,
        wraplength=1100,
        justify="center",
    )
    self.lbl_secuencia.pack(pady=(2, 10))

    self.root.update_idletasks()
    self.dibujar_mensaje_inicial()

  def _retardo_frame(self) -> int:
    return max(2, 18 - self.escala_vel.get())

  def _pausa_paso(self) -> int:
    return max(50, 340 - self.escala_vel.get() * 25)

  def _programar(self, v_ms: int, v_callback):
    self.after_id = self.root.after(v_ms, v_callback)

  def _cancelar_animacion(self):
    if self.after_id is not None:
      self.root.after_cancel(self.after_id)
      self.after_id = None
    self.animando = False

  def dibujar_mensaje_inicial(self):
    self.canvas.delete("all")
    v_w = max(self.canvas.winfo_width(), 400)
    h = max(self.canvas.winfo_height(), 300)

    self.canvas.create_line(
        30, h - 36, v_w - 30, h - 36, fill="#F4A6C1", width=2
    )
    self.canvas.create_text(
        v_w // 2,
        h // 2,
        text="Ingresa N y presiona Generar para ver\nlas barras y la prueba de escritorio",
        font=("Century Gothic", 11, "italic"),
        fill="#DB7093",
        justify="center",
    )

  def iniciar_visualizacion(self):
    self._cancelar_animacion()

    try:
      v_n_objetivo = int(self.entrada_n.get().strip())
      if v_n_objetivo < 0:
        raise ValueError
      if v_n_objetivo > 18:
        messagebox.showwarning(
            "Limite de visualizacion",
            "Se ajustara a N = 18 para mantener la claridad de las barras.",
        )
        v_n_objetivo = 18
        self.entrada_n.delete(0, tk.END)
        self.entrada_n.insert(0, "18")
    except ValueError:
      messagebox.showerror(
          "Valor invalido",
          "Ingresa un numero entero mayor o igual a 0.",
      )
      return

    for v_item in self.tabla.get_children():
      self.tabla.delete(v_item)

    self.canvas.delete("all")
    self.root.update_idletasks()

    v_w = max(self.canvas.winfo_width(), 420)
    h = max(self.canvas.winfo_height(), 320)

    filas = construir_prueba_escritorio(v_n_objetivo)
    v_total_barras = len(filas)
    self.valores_secuencia = []
    self.lbl_secuencia.config(text="Secuencia: ")
    self.lbl_estado.config(text="Ejecutando...")
    self.animando = True

    v_margen_izq = 34
    v_margen_der = 34
    v_espacio_disp = max(100, v_w - v_margen_izq - v_margen_der)
    v_ancho_barra = max(12, (v_espacio_disp // v_total_barras) - 6)
    espaciado = (
        (v_espacio_disp - (v_ancho_barra * v_total_barras)) // (v_total_barras + 1)
        if v_total_barras > 1
        else max(12, (v_espacio_disp - v_ancho_barra) // 2)
    )

    max_valor = max((v_f["resultado"] for v_f in filas), default=1)
    max_valor = max(max_valor, 1)

    y_suelo = h - 38
    self.canvas.create_line(
        v_margen_izq - 8, y_suelo, v_w - v_margen_der + 8, y_suelo, fill="#F4A6C1", width=2
    )

    self.animar_fila(
        filas=filas,
        indice=0,
        ancho=v_ancho_barra,
        espaciado=espaciado,
        margen=v_margen_izq,
        y_suelo=y_suelo,
        h=h,
        max_valor=max_valor,
    )

  def animar_fila(
      self,
      filas: list[dict],
      indice: int,
      ancho: int,
      espaciado: int,
      margen: int,
      y_suelo: int,
      h: int,
      max_valor: int,
  ):
    if not self.animando:
      return

    if indice >= len(filas):
      self.animando = False
      self.lbl_estado.config(text="Completado")
      self.lbl_paso_actual.config(
          text=f"Prueba completada para n = 0 .. {len(filas) - 1}"
      )
      return

    v_fila = filas[indice]
    valor = v_fila["resultado"]

    self.lbl_paso_actual.config(
        text=(
            f"n = {v_fila['n']} | {v_fila['condicion']} | "
            f"{v_fila['expresion']} -> fibo({v_fila['n']}) = {valor}"
        )
    )

    self.tabla.tag_configure("fila_activa", background="#FFE0EC")
    v_row_id = self.tabla.insert(
        "",
        tk.END,
        values=(
            v_fila["n"],
            v_fila["f_n1"],
            v_fila["f_n2"],
            v_fila["expresion"],
            valor,
        ),
        tags=("fila_activa",),
    )
    self.tabla.see(v_row_id)

    v_hijos = self.tabla.get_children()
    if len(v_hijos) > 1:
      self.tabla.item(v_hijos[-2], tags=())

    self.valores_secuencia.append(str(valor))
    self.lbl_secuencia.config(
        text="Secuencia: " + ", ".join(self.valores_secuencia)
    )

    v_altura_util = max(70, h - 105)
    v_altura_final = int((valor / max_valor) * v_altura_util) + (
        6 if valor == 0 else 10
    )

    x1 = margen + indice * (ancho + espaciado)
    x2 = x1 + ancho
    y_final = y_suelo - v_altura_final

    v_color = K_GRADIENTE_BARRAS[indice % len(K_GRADIENTE_BARRAS)]
    barra_id = self.canvas.create_rectangle(
        x1, y_suelo, x2, y_suelo, fill=v_color, outline="#FFFFFF", width=1.5
    )

    self.canvas.create_text(
        (x1 + x2) // 2,
        y_suelo + 15,
        text=f"n={indice}",
        font=("Century Gothic", 8, "bold"),
        fill=K_COLOR_SUBTEXTO,
    )

    self.crecer_barra(
        barra_id=barra_id,
        x1=x1,
        x2=x2,
        y_suelo=y_suelo,
        y_actual=y_suelo,
        y_final=y_final,
        valor=valor,
        filas=filas,
        indice=indice,
        ancho=ancho,
        espaciado=espaciado,
        margen=margen,
        h=h,
        max_valor=max_valor,
    )

  def crecer_barra(
      self,
      barra_id: int,
      x1: int,
      x2: int,
      y_suelo: int,
      y_actual: int,
      y_final: int,
      valor: int,
      filas: list[dict],
      indice: int,
      ancho: int,
      espaciado: int,
      margen: int,
      h: int,
      max_valor: int,
  ):
    if not self.animando:
      return

    v_paso = max(3, int(6 + self.escala_vel.get() * 1.2))
    if y_actual > y_final:
      v_siguiente_y = max(y_final, y_actual - v_paso)
      self.canvas.coords(barra_id, x1, v_siguiente_y, x2, y_suelo)
      self._programar(
          self._retardo_frame(),
          lambda: self.crecer_barra(
              barra_id,
              x1,
              x2,
              y_suelo,
              v_siguiente_y,
              y_final,
              valor,
              filas,
              indice,
              ancho,
              espaciado,
              margen,
              h,
              max_valor,
          ),
      )
    else:
      v_cx = (x1 + x2) // 2
      self.canvas.create_text(
          v_cx,
          y_final - 12,
          text=str(valor),
          font=("Century Gothic", 9, "bold"),
          fill=K_COLOR_TEXTO,
      )

      self._programar(
          self._pausa_paso(),
          lambda: self.animar_fila(
              filas,
              indice + 1,
              ancho,
              espaciado,
              margen,
              y_suelo,
              h,
              max_valor,
          ),
      )

  def limpiar(self):
    self._cancelar_animacion()
    self.entrada_n.delete(0, tk.END)
    self.entrada_n.insert(0, "10")
    for v_item in self.tabla.get_children():
      self.tabla.delete(v_item)
    self.lbl_paso_actual.config(text="Esperando ejecucion...")
    self.lbl_secuencia.config(text="Secuencia: --")
    self.lbl_estado.config(text="Listo")
    self.dibujar_mensaje_inicial()


if __name__ == "__main__":
  v_root = tk.Tk()
  v_app = AppFibonacciPizarra(v_root)
  v_root.mainloop()