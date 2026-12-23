import tkinter as tk
from tkinter import messagebox, ttk


K_PALETA_PASTEL_N = {
    1: ("#FFE4EC", "#D97B9B"),   # Rosa chicle pastel
    2: ("#E8F6FF", "#6BA5CC"),   # Celeste pastel
    3: ("#F3E8FF", "#9E78C9"),   # Lavanda pastel
    4: ("#FFF3D6", "#D4A34A"),   # Durazno / mantequilla pastel
    5: ("#E6F9F0", "#4FA882"),   # Menta pastel
    6: ("#FFEAD9", "#D98A54"),   # Coral suave pastel
    7: ("#ECEEFF", "#7782D1"),   # Lila azulado pastel
    8: ("#F9E6F7", "#C46EC0"),   # Orquídea pastel
    9: ("#E6FAF8", "#4AA89F"),   # Turquesa pastel
    10: ("#FFF0F6", "#D66898"),  # Fresa pastel
}


def construir_arbol_traza(v_n, v_nivel=0, v_padre_id=None, v_paso_ref=None, eventos=None, nodos=None):
    if v_paso_ref is None:
        v_paso_ref = [0]
    if eventos is None:
        eventos = []
    if nodos is None:
        nodos = []

    v_nodo_id = len(nodos)
    v_nodo = {
        "id": v_nodo_id,
        "n": v_n,
        "nivel": v_nivel,
        "padre": v_padre_id,
        "izq": None,
        "der": None,
        "valor": None,
        "estado": "pendiente",  # pendiente | activo | resuelto
        "x": 0.0,
        "y": 0.0,
    }
    nodos.append(v_nodo)

    v_paso_ref[0] += 1
    v_sangria = "  " * v_nivel
    eventos.append({
        "paso": v_paso_ref[0],
        "nodo_id": v_nodo_id,
        "llamada": f"esc({v_n})",
        "detalle": f"{v_sangria}Llamada a esc({v_n})",
        "explicacion": f"Se llama a esc({v_n}) en el nivel {v_nivel}.",
        "retorno": "Esperando...",
        "tipo": "call",
    })

    if v_n == 1:
        v_nodo["valor"] = 1
        v_paso_ref[0] += 1
        eventos.append({
            "paso": v_paso_ref[0],
            "nodo_id": v_nodo_id,
            "llamada": f"esc({v_n})",
            "detalle": f"{v_sangria}Caso base n = 1 -> 1",
            "explicacion": "Caso base: esc(1) devuelve 1.",
            "retorno": "1",
            "tipo": "base",
        })
        return 1, v_nodo_id

    if v_n == 2:
        v_nodo["valor"] = 2
        v_paso_ref[0] += 1
        eventos.append({
            "paso": v_paso_ref[0],
            "nodo_id": v_nodo_id,
            "llamada": f"esc({v_n})",
            "detalle": f"{v_sangria}Caso base n = 2 -> 2",
            "explicacion": "Caso base: esc(2) devuelve 2.",
            "retorno": "2",
            "tipo": "base",
        })
        return 2, v_nodo_id

    v_val_izq, v_id_izq = construir_arbol_traza(v_n - 1, v_nivel + 1, v_nodo_id, v_paso_ref, eventos, nodos)
    v_val_der, v_id_der = construir_arbol_traza(v_n - 2, v_nivel + 1, v_nodo_id, v_paso_ref, eventos, nodos)

    v_nodo["izq"] = v_id_izq
    v_nodo["der"] = v_id_der

    v_total = v_val_izq + v_val_der
    v_nodo["valor"] = v_total

    v_paso_ref[0] += 1
    eventos.append({
        "paso": v_paso_ref[0],
        "nodo_id": v_nodo_id,
        "llamada": f"esc({v_n})",
        "detalle": f"{v_sangria}esc({v_n - 1}) + esc({v_n - 2}) = {v_val_izq} + {v_val_der}",
        "explicacion": f"esc({v_n}) suma esc({v_n - 1}) [{v_val_izq}] + esc({v_n - 2}) [{v_val_der}] = {v_total}.",
        "retorno": str(v_total),
        "tipo": "return",
    })
    return v_total, v_nodo_id


def calcular_posiciones_separadas(nodos, v_sep_h=126, v_alto_nivel=122, v_margen_x=80, v_margen_top=64):
    """
    Asigna coordenadas x e y garantizando al menos `sep_h` píxeles entre nodos
    adyacentes en cada nivel y centrando cada nodo padre entre sus hijos.
    """
    if not nodos:
        return 860, 480

    v_contador_hoja = [0]

    def asignar_x_inorder(v_idx):
        v_nd = nodos[v_idx]
        v_izq = v_nd["izq"]
        v_der = v_nd["der"]

        if v_izq is not None:
            asignar_x_inorder(v_izq)

        if v_izq is None and v_der is None:
            v_nd["x"] = v_contador_hoja[0] * v_sep_h
            v_contador_hoja[0] += 1
        elif v_izq is not None and v_der is not None:
            v_nd["x"] = (nodos[v_izq]["x"] + nodos[v_der]["x"]) / 2.0
        elif v_izq is not None:
            v_nd["x"] = nodos[v_izq]["x"]
        else:
            v_nd["x"] = nodos[v_der]["x"]

        if v_der is not None:
            asignar_x_inorder(v_der)

    asignar_x_inorder(0)

    v_niveles = sorted(set(v_nd["nivel"] for v_nd in nodos))
    for v_niv in v_niveles:
        v_en_nivel = sorted([v_nd for v_nd in nodos if v_nd["nivel"] == v_niv], key=lambda v_d: v_d["x"])
        for v_i in range(1, len(v_en_nivel)):
            v_min_x = v_en_nivel[v_i - 1]["x"] + v_sep_h
            if v_en_nivel[v_i]["x"] < v_min_x:
                v_en_nivel[v_i]["x"] = v_min_x

    for v_niv in reversed(v_niveles):
        for v_nd in nodos:
            if v_nd["nivel"] == v_niv:
                v_izq, v_der = v_nd["izq"], v_nd["der"]
                if v_izq is not None and v_der is not None:
                    v_nd["x"] = (nodos[v_izq]["x"] + nodos[v_der]["x"]) / 2.0
                elif v_izq is not None:
                    v_nd["x"] = nodos[v_izq]["x"]
                elif v_der is not None:
                    v_nd["x"] = nodos[v_der]["x"]

    for v_niv in v_niveles:
        v_en_nivel = sorted([v_nd for v_nd in nodos if v_nd["nivel"] == v_niv], key=lambda v_d: v_d["x"])
        for v_i in range(1, len(v_en_nivel)):
            if v_en_nivel[v_i]["x"] - v_en_nivel[v_i - 1]["x"] < v_sep_h:
                v_en_nivel[v_i]["x"] = v_en_nivel[v_i - 1]["x"] + v_sep_h

    v_min_x = min(v_nd["x"] for v_nd in nodos)
    for v_nd in nodos:
        v_nd["x"] = v_nd["x"] - v_min_x + v_margen_x
        v_nd["y"] = v_margen_top + v_nd["nivel"] * v_alto_nivel

    v_max_x = max(v_nd["x"] for v_nd in nodos)
    v_max_y = max(v_nd["y"] for v_nd in nodos)

    v_ancho_total = int(v_max_x + v_margen_x + 40)
    v_alto_total = int(v_max_y + 92)
    return v_ancho_total, v_alto_total


class AppEscaleraFemenina:
    def __init__(self, v_root):
        self.root = v_root
        self.root.title("Escalera Recursiva esc(n) — Arrastrar, Zoom y Colores Pastel")
        self.root.geometry("1260x780")
        self.root.minsize(1000, 650)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#D94E86"
        self.accent_dark = "#8E2452"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.eventos = []
        self.nodos = []
        self.ancho_arbol = 860
        self.alto_arbol = 480
        self.indice_paso = -1
        self.auto_job = None
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4

        # Desplazamiento libre con el mouse (pan)
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last_x = None
        self._drag_last_y = None
        self._arrastrando = False

        self._configurar_estilos()
        self._construir_ui()
        self.generar_traza(n_inicial=6)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Rosa.TButton",
            background=self.accent,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
            borderwidth=0,
        )
        style.map("Rosa.TButton", background=[("active", self.accent_dark)])

        style.configure(
            "Suave.TButton",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6),
            borderwidth=1,
            relief="solid",
        )
        style.map("Suave.TButton", background=[("active", "#F8CFE0")])

        style.configure(
            "Traza.Treeview",
            background="#FFFFFF",
            foreground=self.text_main,
            fieldbackground="#FFFFFF",
            rowheight=27,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        v_header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        v_header.pack(fill="x")

        tk.Label(
            v_header,
            text="✨ Función Recursiva esc(n) — Mover, Zoom y Colores Pastel",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            v_header,
            text="Resultado: —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        v_controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        v_controls.pack(fill="x")

        tk.Label(
            v_controls,
            text="Valor de n (1–10):",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="6")
        v_spin = tk.Spinbox(
            v_controls,
            from_=1,
            to=10,
            width=5,
            textvariable=self.var_n,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
        )
        v_spin.pack(side="left", padx=(8, 12))

        ttk.Button(v_controls, text="Generar", style="Rosa.TButton", command=self.on_generar).pack(side="left", padx=4)
        ttk.Button(v_controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=4)
        ttk.Button(v_controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=4)
        self.btn_auto = ttk.Button(v_controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=4)
        ttk.Button(v_controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=4)

        self.btn_zoom = ttk.Button(v_controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista_canvas)
        self.btn_zoom.pack(side="left", padx=(10, 4))

        self.lbl_paso = tk.Label(
            v_controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        v_body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        v_body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        v_left_card = tk.Frame(v_body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        v_body.add(v_left_card, stretch="always", minsize=560)

        v_top_left = tk.Frame(v_left_card, bg=self.bg_card, padx=12, pady=8)
        v_top_left.pack(fill="x")

        tk.Label(
            v_top_left,
            text="🌸 Árbol Pastel (Arrastra para mover · Rueda para zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        v_leyenda = tk.Frame(v_top_left, bg=self.bg_card)
        v_leyenda.pack(side="right")
        self._agregar_muestra_pastel(v_leyenda, 1, "n=1")
        self._agregar_muestra_pastel(v_leyenda, 2, "n=2")
        self._agregar_muestra_pastel(v_leyenda, 3, "n=3")
        self._agregar_muestra_pastel(v_leyenda, 4, "n=4")
        self._agregar_muestra_pastel(v_leyenda, 5, "n=5")
        self._agregar_muestra_pastel(v_leyenda, 6, "n≥6")

        v_canvas_wrap = tk.Frame(v_left_card, bg=self.bg_card)
        v_canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(v_canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        v_scroll_x = ttk.Scrollbar(v_canvas_wrap, orient="horizontal", command=self._on_scroll_x)
        v_scroll_y = ttk.Scrollbar(v_canvas_wrap, orient="vertical", command=self._on_scroll_y)
        self.canvas.configure(xscrollcommand=v_scroll_x.set, yscrollcommand=v_scroll_y.set)

        v_scroll_y.pack(side="right", fill="y")
        v_scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_arbol(self._id_nodo_enfocado()))
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda v_e: self._aplicar_zoom(1.12, v_e.x, v_e.y))
        self.canvas.bind("<Button-5>", lambda v_e: self._aplicar_zoom(1 / 1.12, v_e.x, v_e.y))

        # Arrastrar con clic izquierdo o clic central
        for v_seq_press in ("<ButtonPress-1>", "<ButtonPress-2>"):
            self.canvas.bind(v_seq_press, self._on_drag_start)
        for v_seq_motion in ("<B1-Motion>", "<B2-Motion>"):
            self.canvas.bind(v_seq_motion, self._on_drag_move)
        for v_seq_release in ("<ButtonRelease-1>", "<ButtonRelease-2>"):
            self.canvas.bind(v_seq_release, self._on_drag_end)

        self.lbl_explicacion = tk.Label(
            v_left_card,
            text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        v_right_panel = tk.Frame(v_body, bg=self.bg_main)
        v_body.add(v_right_panel, stretch="never", minsize=400)

        v_reglas_card = tk.Frame(
            v_right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        v_reglas_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            v_reglas_card,
            text="Definición esc(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            v_reglas_card,
            text="• n == 1 → 1  (caso base)\n• n == 2 → 2  (caso base)\n• n > 2  → esc(n - 1) + esc(n - 2)",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        v_tabla_card = tk.Frame(v_right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        v_tabla_card.pack(fill="both", expand=True)

        tk.Label(
            v_tabla_card,
            text="📋 Tabla de Prueba de Escritorio",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        v_cols = ("paso", "llamada", "detalle", "retorno")
        self.tree = ttk.Treeview(v_tabla_card, columns=v_cols, show="headings", style="Traza.Treeview")
        self.tree.heading("paso", text="#")
        self.tree.heading("llamada", text="Llamada")
        self.tree.heading("detalle", text="Operación / Nivel")
        self.tree.heading("retorno", text="Retorno")

        self.tree.column("paso", width=40, anchor="center")
        self.tree.column("llamada", width=74, anchor="center")
        self.tree.column("detalle", width=195, anchor="w")
        self.tree.column("retorno", width=85, anchor="center")

        v_tree_scroll = ttk.Scrollbar(v_tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_tree_scroll.set)
        v_tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _agregar_muestra_pastel(self, v_parent, v_n_clave, v_texto):
        fill, v_border = K_PALETA_PASTEL_N[v_n_clave]
        v_item = tk.Frame(v_parent, bg=self.bg_card)
        v_item.pack(side="left", padx=4)
        v_c = tk.Canvas(v_item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        v_c.pack(side="left", padx=(0, 2))
        v_c.create_rectangle(1, 1, 11, 11, fill=fill, outline=v_border, width=1.5)
        tk.Label(v_item, text=v_texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def _on_drag_start(self, v_event):
        self._drag_last_x = v_event.x
        self._drag_last_y = v_event.y
        self._arrastrando = True
        self.canvas.configure(cursor="hand2")

    def _on_drag_move(self, v_event):
        if not self._arrastrando or self._drag_last_x is None or self._drag_last_y is None:
            return
        v_dx = v_event.x - self._drag_last_x
        v_dy = v_event.y - self._drag_last_y
        self._drag_last_x = v_event.x
        self._drag_last_y = v_event.y
        self.pan_x += v_dx
        self.pan_y += v_dy
        self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_drag_end(self, _event):
        self._arrastrando = False
        self._drag_last_x = None
        self._drag_last_y = None
        self.canvas.configure(cursor="fleur")

    def _on_scroll_x(self, *v_args):
        if v_args[0] == "moveto":
            v_frac = float(v_args[1])
            v_cw = max(1.0, float(self.canvas.winfo_width()))
            v_total_w = max(v_cw, self.ancho_arbol * self.zoom)
            self.pan_x = -v_frac * max(0.0, v_total_w - v_cw)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif v_args[0] == "scroll":
            v_paso = float(v_args[1]) * (90.0 if v_args[2] == "units" else 260.0)
            self.pan_x -= v_paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_scroll_y(self, *v_args):
        if v_args[0] == "moveto":
            v_frac = float(v_args[1])
            v_ch = max(1.0, float(self.canvas.winfo_height()))
            v_total_h = max(v_ch, self.alto_arbol * self.zoom)
            self.pan_y = -v_frac * max(0.0, v_total_h - v_ch)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif v_args[0] == "scroll":
            v_paso = float(v_args[1]) * (90.0 if v_args[2] == "units" else 260.0)
            self.pan_y -= v_paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_mousewheel(self, v_event):
        if v_event.delta > 0:
            self._aplicar_zoom(1.12, v_event.x, v_event.y)
        elif v_event.delta < 0:
            self._aplicar_zoom(1 / 1.12, v_event.x, v_event.y)

    def _aplicar_zoom(self, v_factor, v_cx_screen=None, v_cy_screen=None):
        v_nuevo_zoom = max(self.zoom_min, min(self.zoom_max, self.zoom * v_factor))
        if abs(v_nuevo_zoom - self.zoom) < 1e-4:
            return

        if v_cx_screen is not None and v_cy_screen is not None:
            v_ratio = v_nuevo_zoom / self.zoom
            # Ajustar pan_x / pan_y para que el punto bajo el cursor permanezca fijo
            self.pan_x = v_cx_screen - (v_cx_screen - self.pan_x) * v_ratio
            self.pan_y = v_cy_screen - (v_cy_screen - self.pan_y) * v_ratio

        self.zoom = v_nuevo_zoom
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def resetear_vista_canvas(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def on_generar(self):
        self._detener_auto()
        try:
            v_n = int(self.var_n.get())
        except ValueError:
            messagebox.showwarning("Valor inválido", "Ingresa un número entero entre 1 y 10.")
            return

        if not (1 <= v_n <= 10):
            messagebox.showwarning("Fuera de rango", "Ingresa un valor de n entre 1 y 10.")
            return

        self.pan_x = 0.0
        self.pan_y = 0.0
        self.generar_traza(v_n)

    def generar_traza(self, n_inicial):
        self.eventos = []
        self.nodos = []
        v_resultado_final, _ = construir_arbol_traza(n_inicial, eventos=self.eventos, nodos=self.nodos)
        self.ancho_arbol, self.alto_arbol = calcular_posiciones_separadas(self.nodos)

        self.lbl_resultado.config(text=f"Resultado esc({n_inicial}) = {v_resultado_final}")

        for v_item in self.tree.get_children():
            self.tree.delete(v_item)

        for v_ev in self.eventos:
            self.tree.insert(
                "",
                "end",
                iid=str(v_ev["paso"]),
                values=(v_ev["paso"], v_ev["llamada"], v_ev["detalle"], v_ev["retorno"]),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _reset_estados_nodos(self):
        for v_nd in self.nodos:
            v_nd["estado"] = "pendiente"

    def _id_nodo_enfocado(self):
        if 0 <= self.indice_paso < len(self.eventos):
            return self.eventos[self.indice_paso]["nodo_id"]
        return None

    def _actualizar_vista(self):
        self._reset_estados_nodos()

        for v_i in range(self.indice_paso + 1):
            v_ev = self.eventos[v_i]
            v_nd = self.nodos[v_ev["nodo_id"]]
            if v_ev["tipo"] in ("base", "return"):
                v_nd["estado"] = "resuelto"
            elif v_nd["estado"] != "resuelto":
                v_nd["estado"] = "activo"

        v_total_pasos = len(self.eventos)
        v_actual_num = self.indice_paso + 1
        self.lbl_paso.config(text=f"Paso {v_actual_num} / {v_total_pasos}")

        if 0 <= self.indice_paso < v_total_pasos:
            v_ev_actual = self.eventos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {v_ev_actual['paso']}: {v_ev_actual['explicacion']}")
            iid = str(v_ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_arbol(self._id_nodo_enfocado())

    def _colores_nodo_pastel(self, v_nd, v_es_enfocado):
        v_fill_pastel, v_border_pastel = K_PALETA_PASTEL_N.get(v_nd["n"], ("#FDE8EF", "#C96A92"))

        if v_es_enfocado:
            return v_fill_pastel, self.accent_dark, max(2.0, 3.5 * self.zoom)
        if v_nd["estado"] == "pendiente":
            return "#FFFDFE", v_border_pastel, max(1.0, 1.5 * self.zoom)
        return v_fill_pastel, v_border_pastel, max(1.2, 2.2 * self.zoom)

    def _dibujar_caja_nodo(self, v_x, v_y, v_w, v_h, fill, outline, width):
        v_r = max(4.0, 10.0 * self.zoom)
        v_x0, v_y0, v_x1, v_y1 = v_x - v_w / 2, v_y - v_h / 2, v_x + v_w / 2, v_y + v_h / 2
        v_puntos = [
            v_x0 + v_r, v_y0,
            v_x1 - v_r, v_y0,
            v_x1, v_y0,
            v_x1, v_y0 + v_r,
            v_x1, v_y1 - v_r,
            v_x1, v_y1,
            v_x1 - v_r, v_y1,
            v_x0 + v_r, v_y1,
            v_x0, v_y1,
            v_x0, v_y1 - v_r,
            v_x0, v_y0 + v_r,
            v_x0, v_y0,
        ]
        self.canvas.create_polygon(v_puntos, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_arbol(self, v_id_enfocado):
        self.canvas.delete("all")
        if not self.nodos:
            return

        v_z = self.zoom
        v_cw = max(1.0, float(self.canvas.winfo_width()))
        v_ch = max(1.0, float(self.canvas.winfo_height()))
        v_ancho_escalado = self.ancho_arbol * v_z
        v_alto_escalado = self.alto_arbol * v_z

        v_base_center_x = max(0.0, (v_cw - v_ancho_escalado) / 2.0)
        v_ox = v_base_center_x + self.pan_x
        v_oy = self.pan_y

        v_tam_nivel = max(6, int(round(8 * v_z)))
        v_niveles = sorted(set(v_nd["nivel"] for v_nd in self.nodos))
        for v_niv in v_niveles:
            v_y_niv = next(v_nd["y"] for v_nd in self.nodos if v_nd["nivel"] == v_niv) * v_z + v_oy
            self.canvas.create_line(
                v_ox + 14 * v_z,
                v_y_niv,
                v_ox + v_ancho_escalado - 14 * v_z,
                v_y_niv,
                fill="#FCEEF3",
                dash=(4, 4),
            )
            self.canvas.create_text(
                v_ox + 18 * v_z,
                v_y_niv - 18 * v_z,
                text=f"Nivel {v_niv}",
                anchor="w",
                fill="#C288A3",
                font=("Segoe UI", v_tam_nivel, "bold"),
            )

        v_caja_w, v_caja_h = 72 * v_z, 46 * v_z
        v_tam_titulo = max(7, int(round(9 * v_z)))
        v_tam_sub = max(6, int(round(8 * v_z)))
        v_tam_rama = max(6, int(round(8 * v_z)))

        for v_nd in self.nodos:
            v_px, v_py = v_nd["x"] * v_z + v_ox, v_nd["y"] * v_z + v_oy
            _, v_border_padre = K_PALETA_PASTEL_N.get(v_nd["n"], ("#FDE8EF", "#C96A92"))
            for v_etiqueta_rama, v_h_idx in (("n-1", v_nd["izq"]), ("n-2", v_nd["der"])):
                if v_h_idx is not None:
                    v_hijo = self.nodos[v_h_idx]
                    v_hx, v_hy = v_hijo["x"] * v_z + v_ox, v_hijo["y"] * v_z + v_oy
                    v_activa = v_hijo["estado"] != "pendiente"
                    _, v_border_hijo = K_PALETA_PASTEL_N.get(v_hijo["n"], ("#FDE8EF", "#C96A92"))
                    v_color_linea = v_border_hijo if v_activa else "#E8C8D5"
                    v_grosor = max(1.0, (2.4 if v_activa else 1.4) * v_z)

                    v_y_inicio = v_py + v_caja_h / 2
                    v_y_fin = v_hy - v_caja_h / 2
                    self.canvas.create_line(v_px, v_y_inicio, v_hx, v_y_fin, fill=v_color_linea, width=v_grosor)

                    v_mx = v_px + (v_hx - v_px) * 0.42 + (-18 if v_etiqueta_rama == "n-1" else 18) * v_z
                    v_my = v_y_inicio + (v_y_fin - v_y_inicio) * 0.42
                    self.canvas.create_text(
                        v_mx,
                        v_my,
                        text=v_etiqueta_rama,
                        fill=v_border_padre if v_activa else "#B68DA1",
                        font=("Segoe UI", v_tam_rama, "bold"),
                    )

        for v_nd in self.nodos:
            v_x, v_y = v_nd["x"] * v_z + v_ox, v_nd["y"] * v_z + v_oy
            v_fill_c, v_outline_c, v_grosor = self._colores_nodo_pastel(v_nd, v_nd["id"] == v_id_enfocado)
            self._dibujar_caja_nodo(v_x, v_y, v_caja_w, v_caja_h, v_fill_c, v_outline_c, v_grosor)

            self.canvas.create_text(
                v_x,
                v_y - 9 * v_z,
                text=f"esc({v_nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", v_tam_titulo, "bold"),
            )

            v_subtexto = f"= {v_nd['valor']}" if v_nd["estado"] == "resuelto" else ("base" if v_nd["n"] in (1, 2) else "?")
            v_color_sub = self.accent_dark if v_nd["estado"] == "resuelto" else self.text_muted
            self.canvas.create_text(
                v_x,
                v_y + 10 * v_z,
                text=v_subtexto,
                fill=v_color_sub,
                font=("Segoe UI", v_tam_sub, "bold"),
            )

        # Sincronizar barras de desplazamiento con el desplazamiento actual
        v_bbox = self.canvas.bbox("all")
        if v_bbox:
            v_x0, v_y0, v_x1, v_y1 = v_bbox
            v_pad_x = max(80.0, v_cw * 0.5)
            v_pad_y = max(80.0, v_ch * 0.5)
            v_rx0 = min(v_x0 - v_pad_x, 0.0)
            v_ry0 = min(v_y0 - v_pad_y, 0.0)
            v_rx1 = max(v_x1 + v_pad_x, v_cw)
            v_ry1 = max(v_y1 + v_pad_y, v_ch)
            self.canvas.configure(scrollregion=(v_rx0, v_ry0, v_rx1, v_ry1))

    def paso_siguiente(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.indice_paso += 1
            self._actualizar_vista()
        else:
            self._detener_auto()

    def paso_anterior(self):
        self._detener_auto()
        if self.indice_paso >= 0:
            self.indice_paso -= 1
            self._actualizar_vista()

    def reiniciar_pasos(self):
        self._detener_auto()
        self.indice_paso = -1
        self._actualizar_vista()

    def toggle_auto(self):
        if self.auto_job is not None:
            self._detener_auto()
        else:
            if self.indice_paso >= len(self.eventos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(650, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    v_root = tk.Tk()
    v_app = AppEscaleraFemenina(v_root)
    v_root.mainloop()
