import tkinter as tk
from tkinter import messagebox, ttk


K_PALETA_NODOS = {
    "base": ("#E7F8F1", "#3E9E7E"),       # Menta pastel para caso base (n < 10)
    "interna": ("#F3E8FF", "#9E78C9"),    # Lavanda pastel para S(n / 10)
    "externa": ("#FFE4EC", "#D96B94"),    # Rosa pastel para S(interno + residuo)
    "raiz": ("#FFF0D9", "#D49B42"),       # Durazno pastel para llamada inicial
}


def generar_traza_s(v_n):
    """
    Genera los pasos de la prueba de escritorio y los nodos visuales para S(n):
      - Si n < 10: devuelve n
      - Si n >= 10: evalúa S(S(n / 10) + (n % 10))
    """
    v_pasos = []
    v_nodos = []
    v_contador_paso = [0]

    def recorrer(v_valor_n, nivel=0, padre_id=None, rol="raiz", origen_suma=""):
        v_contador_paso[0] += 1
        v_num_paso = v_contador_paso[0]
        v_nodo_id = len(v_nodos)

        v_llamada_str = f"S({v_valor_n})"
        if origen_suma:
            v_llamada_str += f" <- {origen_suma}"

        v_nodo = {
            "id": v_nodo_id,
            "n": v_valor_n,
            "paso_aparicion": v_num_paso,
            "nivel": nivel,
            "padre": padre_id,
            "hijos": [],  # lista de (etiqueta_rama, id_hijo)
            "rol": "base" if v_valor_n < 10 else rol,
            "resultado": None,
            "estado": "pendiente",  # pendiente | activo | resuelto
            "x": 0.0,
            "y": 0.0,
        }
        v_nodos.append(v_nodo)

        if padre_id is not None:
            v_nodos[padre_id]["hijos"].append((origen_suma if origen_suma else "n / 10", v_nodo_id))

        if v_valor_n < 10:
            v_nodo["resultado"] = v_valor_n
            v_pasos.append({
                "paso": v_num_paso,
                "nodo_id": v_nodo_id,
                "llamada": v_llamada_str,
                "menor_10": "Sí",
                "div_10": "—",
                "mod_10": "—",
                "que_hace": f"Devuelve {v_valor_n}",
                "explicacion": f"Como {v_valor_n} < 10, se cumple el caso base y S({v_valor_n}) devuelve {v_valor_n}.",
                "resultado": str(v_valor_n),
                "tipo": "base",
            })
            return v_valor_n, v_nodo_id

        v_cociente = v_valor_n // 10
        v_residuo = v_valor_n % 10
        v_que_hace = f"S(S({v_cociente}) + {v_residuo}) -> primero se resuelve lo de adentro: S({v_cociente})"

        v_pasos.append({
            "paso": v_num_paso,
            "nodo_id": v_nodo_id,
            "llamada": v_llamada_str,
            "menor_10": "No",
            "div_10": str(v_cociente),
            "mod_10": str(v_residuo),
            "que_hace": v_que_hace,
            "explicacion": (
                f"En S({v_valor_n}): {v_valor_n} / 10 = {v_cociente} y {v_valor_n} % 10 = {v_residuo}. "
                f"Primero se evalúa la llamada interna S({v_cociente})."
            ),
            "resultado": "Esperar",
            "tipo": "call",
        })

        # 1) Resolver llamada recursiva interna S(n / 10)
        v_val_interno, _ = recorrer(v_cociente, nivel + 1, v_nodo_id, rol="interna", origen_suma="")

        # 2) Resolver llamada externa S(val_interno + residuo)
        v_suma_externa = v_val_interno + v_residuo
        v_etiqueta = f"{v_val_interno} + {v_residuo}"
        v_val_final, _ = recorrer(v_suma_externa, nivel + 1, v_nodo_id, rol="externa", origen_suma=v_etiqueta)

        v_nodo["resultado"] = v_val_final
        return v_val_final, v_nodo_id

    v_resultado_total, _ = recorrer(v_n, nivel=0, padre_id=None, rol="raiz", origen_suma="")
    return v_resultado_total, v_pasos, v_nodos


def calcular_layout_ordenado(v_nodos, v_sep_h=150, v_alto_nivel=128, v_margen_x=90, v_margen_top=70):
    """
    Ordena los nodos sin encimarse: coloca hojas en orden con separación amplia
    y centra cada nodo padre entre sus hijos.
    """
    if not v_nodos:
        return 820, 460

    v_hoja_idx = [0]

    def asignar_x(v_idx):
        v_nd = v_nodos[v_idx]
        v_hijos_ids = [v_h_id for _, v_h_id in v_nd["hijos"]]

        if not v_hijos_ids:
            v_nd["x"] = v_hoja_idx[0] * v_sep_h
            v_hoja_idx[0] += 1
            return

        for v_h_id in v_hijos_ids:
            asignar_x(v_h_id)

        v_nd["x"] = sum(v_nodos[v_h_id]["x"] for v_h_id in v_hijos_ids) / len(v_hijos_ids)

    asignar_x(0)

    v_niveles = sorted(set(v_nd["nivel"] for v_nd in v_nodos))
    for v_niv in v_niveles:
        v_en_niv = sorted([v_nd for v_nd in v_nodos if v_nd["nivel"] == v_niv], key=lambda v_d: v_d["x"])
        for v_i in range(1, len(v_en_niv)):
            if v_en_niv[v_i]["x"] - v_en_niv[v_i - 1]["x"] < v_sep_h:
                v_en_niv[v_i]["x"] = v_en_niv[v_i - 1]["x"] + v_sep_h

    for v_niv in reversed(v_niveles):
        for v_nd in v_nodos:
            if v_nd["nivel"] == v_niv and v_nd["hijos"]:
                v_hijos_ids = [v_h_id for _, v_h_id in v_nd["hijos"]]
                v_nd["x"] = sum(v_nodos[v_h_id]["x"] for v_h_id in v_hijos_ids) / len(v_hijos_ids)

    for v_niv in v_niveles:
        v_en_niv = sorted([v_nd for v_nd in v_nodos if v_nd["nivel"] == v_niv], key=lambda v_d: v_d["x"])
        for v_i in range(1, len(v_en_niv)):
            if v_en_niv[v_i]["x"] - v_en_niv[v_i - 1]["x"] < v_sep_h:
                v_en_niv[v_i]["x"] = v_en_niv[v_i - 1]["x"] + v_sep_h

    v_min_x = min(v_nd["x"] for v_nd in v_nodos)
    for v_nd in v_nodos:
        v_nd["x"] = v_nd["x"] - v_min_x + v_margen_x
        v_nd["y"] = v_margen_top + v_nd["nivel"] * v_alto_nivel

    v_max_x = max(v_nd["x"] for v_nd in v_nodos)
    v_max_y = max(v_nd["y"] for v_nd in v_nodos)

    return int(v_max_x + v_margen_x + 40), int(v_max_y + 95)


class AppRecursionAnidadaS:
    def __init__(self, v_root):
        self.root = v_root
        self.root.title("✨ Recursión Anidada S(n) — Prueba de Escritorio Interactiva")
        self.root.geometry("1320x800")
        self.root.minsize(1040, 660)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#C84B7E"
        self.accent_dark = "#7D1E48"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.pasos = []
        self.nodos = []
        self.ancho_arbol = 820
        self.alto_arbol = 460
        self.indice_paso = -1
        self.auto_job = None

        # Zoom y desplazamiento con mouse
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last = None

        self._configurar_estilos()
        self._construir_ui()
        self.cargar_numero(789)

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
            rowheight=28,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background="#B97A95",
            foreground="#FFFFFF",
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        # Encabezado
        v_header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        v_header.pack(fill="x")

        tk.Label(
            v_header,
            text="🌷 Recursión Anidada S(n) — Prueba de Escritorio Detallada",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            v_header,
            text="Resultado S(789) = —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        # Barra de controles
        v_controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        v_controls.pack(fill="x")

        tk.Label(
            v_controls,
            text="Número n:",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="789")
        v_entry_n = tk.Entry(
            v_controls,
            textvariable=self.var_n,
            width=9,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
            highlightbackground="#E6B8CA",
            highlightthickness=1,
        )
        v_entry_n.pack(side="left", padx=(6, 8))
        v_entry_n.bind("<Return>", lambda _e: self.on_calcular())

        ttk.Button(v_controls, text="Calcular", style="Rosa.TButton", command=self.on_calcular).pack(side="left", padx=3)
        ttk.Button(v_controls, text="Ejemplo 789", style="Suave.TButton", command=lambda: self.cargar_numero(789)).pack(side="left", padx=3)
        ttk.Button(v_controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=3)
        ttk.Button(v_controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=3)
        self.btn_auto = ttk.Button(v_controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=3)
        ttk.Button(v_controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=3)
        self.btn_zoom = ttk.Button(v_controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista)
        self.btn_zoom.pack(side="left", padx=(8, 3))

        self.lbl_paso = tk.Label(
            v_controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        # Cuerpo principal dividido
        v_body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        v_body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        # Izquierda: Diagrama visual de llamadas anidadas
        v_left_card = tk.Frame(v_body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        v_body.add(v_left_card, stretch="always", minsize=460)

        v_top_left = tk.Frame(v_left_card, bg=self.bg_card, padx=12, pady=8)
        v_top_left.pack(fill="x")

        tk.Label(
            v_top_left,
            text="🌸 Flujo Visual de Llamadas Anidadas (Arrastra · Zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        v_leyenda = tk.Frame(v_top_left, bg=self.bg_card)
        v_leyenda.pack(side="right")
        self._badge(v_leyenda, "raiz", "Inicial")
        self._badge(v_leyenda, "interna", "Interna")
        self._badge(v_leyenda, "externa", "Externa")
        self._badge(v_leyenda, "base", "Base (<10)")

        v_canvas_wrap = tk.Frame(v_left_card, bg=self.bg_card)
        v_canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(v_canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        v_scroll_x = ttk.Scrollbar(v_canvas_wrap, orient="horizontal", command=self._scroll_x)
        v_scroll_y = ttk.Scrollbar(v_canvas_wrap, orient="vertical", command=self._scroll_y)
        self.canvas.configure(xscrollcommand=v_scroll_x.set, yscrollcommand=v_scroll_y.set)

        v_scroll_y.pack(side="right", fill="y")
        v_scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_diagrama())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda v_e: self._aplicar_zoom(1.12, v_e.x, v_e.y))
        self.canvas.bind("<Button-5>", lambda v_e: self._aplicar_zoom(1 / 1.12, v_e.x, v_e.y))
        self.canvas.bind("<ButtonPress-1>", self._drag_start)
        self.canvas.bind("<B1-Motion>", self._drag_move)
        self.canvas.bind("<ButtonRelease-1>", self._drag_end)

        self.lbl_explicacion = tk.Label(
            v_left_card,
            text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        # Derecha: Regla matemática + Tabla de prueba de escritorio
        v_right_panel = tk.Frame(v_body, bg=self.bg_main)
        v_body.add(v_right_panel, stretch="never", minsize=560)

        v_regla_card = tk.Frame(
            v_right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        v_regla_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            v_regla_card,
            text="Definición recursiva anidada S(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            v_regla_card,
            text="• S(n) = n                 si n < 10\n• S(n) = S(S(n / 10) + (n % 10))   si n ≥ 10",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        v_tabla_card = tk.Frame(v_right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        v_tabla_card.pack(fill="both", expand=True)

        tk.Label(
            v_tabla_card,
            text="📋 Prueba de Escritorio (Paso a Paso)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        v_cols = ("paso", "llamada", "menor_10", "div_10", "mod_10", "que_hace", "resultado")
        self.tree = ttk.Treeview(v_tabla_card, columns=v_cols, show="headings", style="Traza.Treeview")

        v_encabezados = {
            "paso": ("Paso", 46, "center"),
            "llamada": ("Llamada", 118, "center"),
            "menor_10": ("¿n < 10?", 68, "center"),
            "div_10": ("n / 10", 60, "center"),
            "mod_10": ("n % 10", 60, "center"),
            "que_hace": ("¿Qué hace?", 255, "w"),
            "resultado": ("Resultado", 76, "center"),
        }

        for v_col, (v_texto, v_ancho, v_ancla) in v_encabezados.items():
            self.tree.heading(v_col, text=v_texto)
            self.tree.column(v_col, width=v_ancho, anchor=v_ancla)

        v_tree_scroll = ttk.Scrollbar(v_tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_tree_scroll.set)
        v_tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _badge(self, v_parent, rol, v_texto):
        fill, v_border = K_PALETA_NODOS[rol]
        v_item = tk.Frame(v_parent, bg=self.bg_card)
        v_item.pack(side="left", padx=4)
        v_c = tk.Canvas(v_item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        v_c.pack(side="left", padx=(0, 2))
        v_c.create_rectangle(1, 1, 11, 11, fill=fill, outline=v_border, width=1.5)
        tk.Label(v_item, text=v_texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def on_calcular(self):
        self._detener_auto()
        v_texto = self.var_n.get().strip()
        try:
            v_n = int(v_texto)
        except ValueError:
            messagebox.showwarning("Entrada inválida", "Ingresa un número entero positivo (por ejemplo, 789).")
            return

        if v_n < 0:
            messagebox.showwarning("Número negativo", "Ingresa un número entero mayor o igual a 0.")
            return

        self.cargar_numero(v_n)

    def cargar_numero(self, v_n):
        self.var_n.set(str(v_n))
        self.pan_x = 0.0
        self.pan_y = 0.0
        v_resultado_final, self.pasos, self.nodos = generar_traza_s(v_n)
        self.ancho_arbol, self.alto_arbol = calcular_layout_ordenado(self.nodos)
        self.lbl_resultado.config(text=f"Resultado S({v_n}) = {v_resultado_final}")

        for v_fila in self.tree.get_children():
            self.tree.delete(v_fila)

        for v_p in self.pasos:
            self.tree.insert(
                "",
                "end",
                iid=str(v_p["paso"]),
                values=(
                    v_p["paso"],
                    v_p["llamada"],
                    v_p["menor_10"],
                    v_p["div_10"],
                    v_p["mod_10"],
                    v_p["que_hace"],
                    v_p["resultado"],
                ),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _actualizar_vista(self):
        for v_nd in self.nodos:
            v_nd["estado"] = "pendiente"

        v_nodo_actual_id = None
        for v_i in range(self.indice_paso + 1):
            v_ev = self.pasos[v_i]
            v_nd = self.nodos[v_ev["nodo_id"]]
            v_nodo_actual_id = v_nd["id"]
            if v_ev["tipo"] == "base":
                v_nd["estado"] = "resuelto"
            elif v_nd["estado"] != "resuelto":
                v_nd["estado"] = "activo"

        v_total_pasos = len(self.pasos)
        self.lbl_paso.config(text=f"Paso {self.indice_paso + 1} / {v_total_pasos}")

        if 0 <= self.indice_paso < v_total_pasos:
            v_ev_actual = self.pasos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {v_ev_actual['paso']}: {v_ev_actual['explicacion']}")
            iid = str(v_ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_diagrama(v_nodo_actual_id)

    def _dibujar_caja(self, v_x, v_y, v_w, v_h, fill, outline, width):
        v_r = max(4.0, 10.0 * self.zoom)
        v_x0, v_y0, v_x1, v_y1 = v_x - v_w / 2, v_y - v_h / 2, v_x + v_w / 2, v_y + v_h / 2
        v_pts = [
            v_x0 + v_r, v_y0, v_x1 - v_r, v_y0, v_x1, v_y0, v_x1, v_y0 + v_r,
            v_x1, v_y1 - v_r, v_x1, v_y1, v_x1 - v_r, v_y1, v_x0 + v_r, v_y1,
            v_x0, v_y1, v_x0, v_y1 - v_r, v_x0, v_y0 + v_r, v_x0, v_y0,
        ]
        self.canvas.create_polygon(v_pts, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_diagrama(self, v_id_enfocado=None):
        self.canvas.delete("all")
        if not self.nodos:
            return

        if v_id_enfocado is None and 0 <= self.indice_paso < len(self.pasos):
            v_id_enfocado = self.pasos[self.indice_paso]["nodo_id"]

        v_z = self.zoom
        v_cw = max(1.0, float(self.canvas.winfo_width()))
        v_ch = max(1.0, float(self.canvas.winfo_height()))
        v_ancho_esc = self.ancho_arbol * v_z
        v_alto_esc = self.alto_arbol * v_z

        v_base_x = max(0.0, (v_cw - v_ancho_esc) / 2.0)
        v_ox = v_base_x + self.pan_x
        v_oy = self.pan_y

        v_caja_w, v_caja_h = 92 * v_z, 48 * v_z
        v_f_titulo = max(7, int(round(9 * v_z)))
        v_f_sub = max(6, int(round(8 * v_z)))
        v_f_rama = max(6, int(round(8 * v_z)))

        # Líneas de conexión y etiquetas de rama
        for v_nd in self.nodos:
            v_px, v_py = v_nd["x"] * v_z + v_ox, v_nd["y"] * v_z + v_oy
            for v_etiqueta, v_h_id in v_nd["hijos"]:
                v_hijo = self.nodos[v_h_id]
                v_hx, v_hy = v_hijo["x"] * v_z + v_ox, v_hijo["y"] * v_z + v_oy
                v_activa = v_hijo["estado"] != "pendiente"
                _, v_b_hijo = K_PALETA_NODOS.get(v_hijo["rol"], ("#FDE8EF", "#C84B7E"))
                v_color_lin = v_b_hijo if v_activa else "#E8C8D5"
                v_grosor = max(1.0, (2.4 if v_activa else 1.4) * v_z)

                v_y_ini = v_py + v_caja_h / 2
                v_y_fin = v_hy - v_caja_h / 2
                self.canvas.create_line(v_px, v_y_ini, v_hx, v_y_fin, fill=v_color_lin, width=v_grosor)

                v_mx = (v_px + v_hx) / 2.0
                v_my = (v_y_ini + v_y_fin) / 2.0
                self.canvas.create_text(
                    v_mx,
                    v_my,
                    text=v_etiqueta,
                    fill=self.accent_dark if v_activa else "#B58BA0",
                    font=("Segoe UI", v_f_rama, "bold"),
                )

        # Nodos
        for v_nd in self.nodos:
            v_x, v_y = v_nd["x"] * v_z + v_ox, v_nd["y"] * v_z + v_oy
            v_fill_c, v_outline_c = K_PALETA_NODOS.get(v_nd["rol"], ("#FDE8EF", "#C84B7E"))
            if v_nd["estado"] == "pendiente":
                v_fill_c = "#FFFDFE"
            v_grosor = max(2.0, (3.5 if v_nd["id"] == v_id_enfocado else 2.0) * v_z)

            self._dibujar_caja(v_x, v_y, v_caja_w, v_caja_h, v_fill_c, v_outline_c, v_grosor)
            self.canvas.create_text(
                v_x,
                v_y - 9 * v_z,
                text=f"S({v_nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", v_f_titulo, "bold"),
            )
            v_estado_txt = f"= {v_nd['resultado']}" if v_nd["estado"] != "pendiente" else f"paso {v_nd['paso_aparicion']}"
            self.canvas.create_text(
                v_x,
                v_y + 10 * v_z,
                text=v_estado_txt,
                fill=self.accent_dark if v_nd["estado"] != "pendiente" else self.text_muted,
                font=("Segoe UI", v_f_sub, "bold"),
            )

        v_bbox = self.canvas.bbox("all")
        if v_bbox:
            v_x0, v_y0, v_x1, v_y1 = v_bbox
            v_pad_x = max(80.0, v_cw * 0.5)
            v_pad_y = max(80.0, v_ch * 0.5)
            self.canvas.configure(
                scrollregion=(
                    min(v_x0 - v_pad_x, 0.0),
                    min(v_y0 - v_pad_y, 0.0),
                    max(v_x1 + v_pad_x, v_cw),
                    max(v_y1 + v_pad_y, v_ch),
                )
            )

    def _drag_start(self, v_event):
        self._drag_last = (v_event.x, v_event.y)
        self.canvas.configure(cursor="hand2")

    def _drag_move(self, v_event):
        if self._drag_last is None:
            return
        self.pan_x += v_event.x - self._drag_last[0]
        self.pan_y += v_event.y - self._drag_last[1]
        self._drag_last = (v_event.x, v_event.y)
        self._dibujar_diagrama()

    def _drag_end(self, _event):
        self._drag_last = None
        self.canvas.configure(cursor="fleur")

    def _scroll_x(self, *v_args):
        if v_args[0] == "moveto":
            v_frac = float(v_args[1])
            v_cw = max(1.0, float(self.canvas.winfo_width()))
            v_total_w = max(v_cw, self.ancho_arbol * self.zoom)
            self.pan_x = -v_frac * max(0.0, v_total_w - v_cw)
            self._dibujar_diagrama()
        elif v_args[0] == "scroll":
            self.pan_x -= float(v_args[1]) * (90.0 if v_args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _scroll_y(self, *v_args):
        if v_args[0] == "moveto":
            v_frac = float(v_args[1])
            v_ch = max(1.0, float(self.canvas.winfo_height()))
            v_total_h = max(v_ch, self.alto_arbol * self.zoom)
            self.pan_y = -v_frac * max(0.0, v_total_h - v_ch)
            self._dibujar_diagrama()
        elif v_args[0] == "scroll":
            self.pan_y -= float(v_args[1]) * (90.0 if v_args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _on_mousewheel(self, v_event):
        if v_event.delta > 0:
            self._aplicar_zoom(1.12, v_event.x, v_event.y)
        elif v_event.delta < 0:
            self._aplicar_zoom(1 / 1.12, v_event.x, v_event.y)

    def _aplicar_zoom(self, v_factor, v_cx, v_cy):
        v_nuevo = max(self.zoom_min, min(self.zoom_max, self.zoom * v_factor))
        if abs(v_nuevo - self.zoom) < 1e-4:
            return
        v_ratio = v_nuevo / self.zoom
        self.pan_x = v_cx - (v_cx - self.pan_x) * v_ratio
        self.pan_y = v_cy - (v_cy - self.pan_y) * v_ratio
        self.zoom = v_nuevo
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_diagrama()

    def resetear_vista(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_diagrama()

    def paso_siguiente(self):
        if self.indice_paso < len(self.pasos) - 1:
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
            if self.indice_paso >= len(self.pasos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.pasos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(700, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    v_root = tk.Tk()
    v_app = AppRecursionAnidadaS(v_root)
    v_root.mainloop()
