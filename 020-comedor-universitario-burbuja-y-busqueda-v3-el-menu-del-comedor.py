import tkinter as tk
from tkinter import ttk


def obtener_platos():
    v_raw = [
        (1, "Aji de gallina", 8, 45),
        (2, "Chairo", 5, 60),
        (3, "Trucha frita", 12, 25),
        (4, "Lomo saltado", 10, 50),
        (5, "Sopa de quinua", 4, 70),
        (6, "Pollo broaster", 9, 40),
        (7, "Cuy chactado", 25, 8),
        (8, "Tallarin saltado", 7, 30),
    ]
    return [
        {
            "orden": v_o,
            "nombre": v_n,
            "precio": v_p,
            "unidades": v_u,
            "ingreso": v_p * v_u,
        }
        for v_o, v_n, v_p, v_u in v_raw
    ]


def antes_en_ranking(v_a, v_b):
    if v_a["ingreso"] != v_b["ingreso"]:
        return v_a["ingreso"] > v_b["ingreso"]
    return v_a["unidades"] > v_b["unidades"]


def burbuja_bandera(v_lista_original):
    v_arr = [dict(v_x) for v_x in v_lista_original]
    v_n = len(v_arr)
    v_comps = 0
    v_inters = 0
    v_pasadas = 0

    for v_i in range(v_n - 1):
        v_pasadas += 1
        v_cambio = False
        for v_j in range(v_n - 1 - v_i):
            v_comps += 1
            if not antes_en_ranking(v_arr[v_j], v_arr[v_j + 1]):
                v_arr[v_j], v_arr[v_j + 1] = v_arr[v_j + 1], v_arr[v_j]
                v_inters += 1
                v_cambio = True
        if not v_cambio:
            break

    return {
        "ordenado": v_arr,
        "comparaciones": v_comps,
        "intercambios": v_inters,
        "pasadas": v_pasadas,
    }


def buscar_nombre_secuencial(v_ranking, v_nombre):
    v_objetivo = v_nombre.strip().lower()
    for v_idx, v_plato in enumerate(v_ranking):
        if v_plato["nombre"].lower() == v_objetivo:
            return v_idx + 1, v_plato
    return -1, None


def buscar_primer_menor_250(v_ranking):
    for v_idx, v_plato in enumerate(v_ranking):
        if v_plato["ingreso"] < 250:
            return v_idx + 1, v_plato
    return -1, None


def resumen_general(v_platos):
    v_total_ing = sum(v_p["ingreso"] for v_p in v_platos)
    v_prom_ing = v_total_ing / len(v_platos)
    v_sobre_prom = sum(1 for v_p in v_platos if v_p["ingreso"] > v_prom_ing)
    v_total_uni = sum(v_p["unidades"] for v_p in v_platos)
    v_mas_vendido = max(v_platos, key=lambda v_p: v_p["unidades"])
    return {
        "total_ingreso": v_total_ing,
        "promedio": v_prom_ing,
        "sobre_promedio": v_sobre_prom,
        "total_unidades": v_total_uni,
        "mas_vendido": v_mas_vendido,
    }


class VentanaComedorFemenina:
    def __init__(self, v_root):
        self.root = v_root
        self.root.title("El Menu del Comedor Universitario")
        self.root.geometry("1120x740")
        self.root.minsize(960, 650)

        self.bg_main = "#FFF8FA"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDECEF"
        self.border_col = "#F7CFD8"
        self.text_dark = "#4A2C3A"
        self.text_muted = "#8D6A79"
        self.accent_rose = "#E76F9A"
        self.accent_rose_hover = "#D45684"
        self.accent_plum = "#9D6B9F"
        self.accent_peach = "#F4978E"

        self.root.configure(bg=self.bg_main)

        self.platos = obtener_platos()
        self.res_orig = burbuja_bandera(self.platos)
        self.ranking = self.res_orig["ordenado"]
        self.stats = resumen_general(self.platos)

        self.escenarios = {
            "Original": self.res_orig,
            "Ya ordenado": burbuja_bandera(self.ranking),
            "Invertido": burbuja_bandera(list(reversed(self.ranking))),
        }

        self.secciones = {}
        self.botones_nav = {}

        self._configurar_estilos()
        self._construir_interfaz()
        self._mostrar_seccion("ranking")

    def _configurar_estilos(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Rosa.Treeview",
            background=self.bg_card,
            foreground=self.text_dark,
            fieldbackground=self.bg_card,
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Rosa.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.text_dark,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Rosa.Treeview",
            background=[("selected", "#FAD2DC")],
            foreground=[("selected", self.text_dark)],
        )

    def _crear_boton_estilizado(self, v_parent, v_texto, v_comando, bg=None, fg="#FFFFFF", padx=14, pady=7, font_size=9):
        v_color_base = bg if bg else self.accent_rose
        return tk.Button(
            v_parent,
            text=v_texto,
            command=v_comando,
            bg=v_color_base,
            fg=fg,
            activebackground=self.accent_rose_hover,
            activeforeground="#FFFFFF",
            font=("Segoe UI", font_size, "bold"),
            relief="flat",
            bd=0,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )

    def _construir_interfaz(self):
        v_header = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=14)
        v_header.pack(fill="x")

        tk.Label(
            v_header,
            text="El Menu del Comedor Universitario",
            font=("Segoe UI", 18, "bold"),
            fg=self.text_dark,
            bg=self.bg_main,
        ).pack(anchor="w")

        tk.Label(
            v_header,
            text="Ranking con burbuja y bandera (ingreso descendente y desempate por unidades) - Busqueda secuencial",
            font=("Segoe UI", 10),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(anchor="w", pady=(2, 0))

        self._construir_kpis()
        self._construir_barra_botones_nav()

        self.area_contenido = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=8)
        self.area_contenido.pack(fill="both", expand=True)

        self.secciones["ranking"] = self._crear_seccion_ranking(self.area_contenido)
        self.secciones["busqueda"] = self._crear_seccion_busqueda(self.area_contenido)
        self.secciones["escenarios"] = self._crear_seccion_escenarios(self.area_contenido)
        self.secciones["interpretacion"] = self._crear_seccion_interpretacion(self.area_contenido)

    def _construir_kpis(self):
        v_kpis = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=4)
        v_kpis.pack(fill="x")

        v_items = [
            ("INGRESO TOTAL", f"S/ {self.stats['total_ingreso']}", "#D84A7E"),
            ("PROMEDIO", f"S/ {self.stats['promedio']:.2f}", "#8E5B94"),
            ("SOBRE PROMEDIO", f"{self.stats['sobre_promedio']} platos", "#C8647B"),
            ("UNIDADES TOTALES", f"{self.stats['total_unidades']} u.", "#D97757"),
            ("MAS VENDIDO", f"{self.stats['mas_vendido']['nombre']} ({self.stats['mas_vendido']['unidades']})", "#B5527C"),
        ]

        for v_idx, (v_titulo, v_valor, v_col) in enumerate(v_items):
            v_card = tk.Frame(
                v_kpis,
                bg=self.bg_card,
                padx=14,
                pady=10,
                highlightbackground=self.border_col,
                highlightthickness=1,
            )
            v_card.grid(row=0, column=v_idx, padx=(0, 10 if v_idx < len(v_items) - 1 else 0), sticky="nsew")
            v_kpis.columnconfigure(v_idx, weight=1)

            tk.Label(v_card, text=v_titulo, font=("Segoe UI", 8, "bold"), fg=self.text_muted, bg=self.bg_card).pack(anchor="w")
            tk.Label(v_card, text=v_valor, font=("Segoe UI", 11, "bold"), fg=v_col, bg=self.bg_card).pack(anchor="w", pady=(3, 0))

    def _construir_barra_botones_nav(self):
        v_barra = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=6)
        v_barra.pack(fill="x", pady=(6, 2))

        v_menu_items = [
            ("ranking", "1-3. Ranking y Barras"),
            ("busqueda", "4. Busqueda Secuencial"),
            ("escenarios", "5. Escenarios y Metricas"),
            ("interpretacion", "6. Interpretacion"),
        ]

        for v_clave, v_etiqueta in v_menu_items:
            v_btn = self._crear_boton_estilizado(
                v_barra,
                v_etiqueta,
                lambda v_k=v_clave: self._mostrar_seccion(v_k),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=16,
                pady=8,
                font_size=10,
            )
            v_btn.pack(side="left", padx=(0, 8))
            self.botones_nav[v_clave] = v_btn

    def _mostrar_seccion(self, v_clave_activa):
        for v_clave, v_frame in self.secciones.items():
            v_frame.pack_forget()
            v_btn = self.botones_nav[v_clave]
            if v_clave == v_clave_activa:
                v_btn.config(bg=self.accent_rose, fg="#FFFFFF")
            else:
                v_btn.config(bg=self.bg_soft, fg=self.text_dark)
        self.secciones[v_clave_activa].pack(fill="both", expand=True)

    def _crear_seccion_ranking(self, v_parent):
        v_frame = tk.Frame(v_parent, bg=self.bg_main)

        v_izq = tk.Frame(
            v_frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        v_der = tk.Frame(
            v_frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_der.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            v_izq,
            text="Ranking Ordenado de Platos",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        v_cols = ("puesto", "plato", "precio", "unidades", "ingreso")
        v_tree = ttk.Treeview(v_izq, columns=v_cols, show="headings", height=9, style="Rosa.Treeview")
        for v_c, v_txt, v_w in [
            ("puesto", "#", 45),
            ("plato", "Plato", 155),
            ("precio", "Precio", 65),
            ("unidades", "Unid.", 65),
            ("ingreso", "Ingreso", 80),
        ]:
            v_tree.heading(v_c, text=v_txt)
            v_tree.column(v_c, width=v_w, anchor="center" if v_c != "plato" else "w")

        for v_idx, v_p in enumerate(self.ranking):
            v_tree.insert(
                "",
                "end",
                values=(v_idx + 1, v_p["nombre"], f"S/ {v_p['precio']}", v_p["unidades"], f"S/ {v_p['ingreso']}"),
            )
        v_tree.pack(fill="both", expand=True)

        tk.Label(
            v_der,
            text="Barras de Ingreso por Plato (S/)",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        tk.Label(
            v_der,
            text=f"Linea punteada: Promedio semanal (S/ {self.stats['promedio']:.2f})",
            font=("Segoe UI", 9),
            fg=self.text_muted,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        v_canvas = tk.Canvas(v_der, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        v_canvas.pack(fill="both", expand=True)

        v_paleta = ["#F48FB1", "#CE93D8", "#F48FB1", "#FFAB91", "#F48FB1", "#CE93D8", "#FFAB91", "#F48FB1"]
        v_max_ing = max(v_p["ingreso"] for v_p in self.ranking)
        v_prom = self.stats["promedio"]

        def dibujar_barras(v_event=None):
            v_canvas.delete("all")
            v_w = v_canvas.winfo_width()
            v_h = v_canvas.winfo_height()
            if v_w < 120 or v_h < 120:
                return

            v_izq_m = 130
            v_der_m = 62
            v_sup_m = 14
            v_inf_m = 26
            v_area_w = max(40, v_w - v_izq_m - v_der_m)
            v_area_h = max(40, v_h - v_sup_m - v_inf_m)
            v_paso = v_area_h / len(self.ranking)
            v_alto_b = max(12, v_paso * 0.62)

            for v_i, v_p in enumerate(self.ranking):
                v_yc = v_sup_m + v_paso * v_i + v_paso / 2
                v_largo = (v_p["ingreso"] / v_max_ing) * v_area_w
                v_canvas.create_text(
                    v_izq_m - 8,
                    v_yc,
                    text=f"{v_i + 1}. {v_p['nombre']}",
                    anchor="e",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold" if v_p["ingreso"] > v_prom else "normal"),
                )
                v_canvas.create_rectangle(v_izq_m, v_yc - v_alto_b / 2, v_izq_m + v_area_w, v_yc + v_alto_b / 2, fill="#FCE4EC", outline="")
                v_canvas.create_rectangle(v_izq_m, v_yc - v_alto_b / 2, v_izq_m + v_largo, v_yc + v_alto_b / 2, fill=v_paleta[v_i % len(v_paleta)], outline="")
                v_canvas.create_text(
                    v_izq_m + v_largo + 7,
                    v_yc,
                    text=f"S/ {v_p['ingreso']}",
                    anchor="w",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold"),
                )

            v_x_prom = v_izq_m + (v_prom / v_max_ing) * v_area_w
            v_canvas.create_line(v_x_prom, v_sup_m - 4, v_x_prom, v_h - v_inf_m + 4, fill=self.accent_plum, dash=(5, 3), width=2)
            v_canvas.create_text(
                v_x_prom,
                v_h - v_inf_m + 14,
                text=f"Prom S/ {v_prom:.1f}",
                fill=self.accent_plum,
                font=("Segoe UI", 8, "bold"),
            )

        v_canvas.bind("<Configure>", dibujar_barras)
        return v_frame

    def _crear_seccion_busqueda(self, v_parent):
        v_frame = tk.Frame(v_parent, bg=self.bg_main)

        v_card1 = tk.Frame(
            v_frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_card1.pack(fill="x", pady=(0, 12))

        tk.Label(
            v_card1,
            text="4(a). Busqueda secuencial por nombre en el ranking",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        v_fila = tk.Frame(v_card1, bg=self.bg_card)
        v_fila.pack(fill="x", pady=10)

        v_entrada = tk.Entry(
            v_fila,
            font=("Segoe UI", 10),
            bg="#FFFBFD",
            fg=self.text_dark,
            insertbackground=self.accent_rose,
            highlightbackground=self.border_col,
            highlightthickness=1,
            relief="flat",
            width=28,
        )
        v_entrada.insert(0, "Trucha frita")
        v_entrada.pack(side="left", padx=(0, 10), ipady=5)

        v_res_lbl = tk.Label(v_card1, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        v_res_lbl.pack(anchor="w")

        def ejecutar_busqueda(v_texto=None):
            v_nombre = v_texto if v_texto is not None else v_entrada.get()
            v_entrada.delete(0, "end")
            v_entrada.insert(0, v_nombre)
            v_puesto, v_plato = buscar_nombre_secuencial(self.ranking, v_nombre)
            if v_plato:
                v_res_lbl.config(
                    text=f"Encontrado: '{v_plato['nombre']}' esta en el puesto #{v_puesto} (Ingreso: S/ {v_plato['ingreso']}, {v_plato['unidades']} u.)",
                    fg="#B83B6F",
                )
            else:
                v_res_lbl.config(
                    text=f"'{v_nombre.strip()}' no figura en el ranking (resultado: -1).",
                    fg=self.accent_plum,
                )

        self._crear_boton_estilizado(v_fila, "Buscar", lambda: ejecutar_busqueda(), bg=self.accent_rose).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(v_fila, "Existe: Trucha frita", lambda: ejecutar_busqueda("Trucha frita"), bg=self.accent_plum).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(v_fila, "No existe: Arroz con pollo", lambda: ejecutar_busqueda("Arroz con pollo"), bg=self.accent_peach).pack(side="left")

        ejecutar_busqueda("Trucha frita")

        v_card2 = tk.Frame(
            v_frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_card2.pack(fill="x")

        tk.Label(
            v_card2,
            text="4(b). Primer plato del ranking con ingreso menor a S/ 250",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        v_p_250, v_pl_250 = buscar_primer_menor_250(self.ranking)
        if v_pl_250:
            v_txt_250 = f"Puesto #{v_p_250}: {v_pl_250['nombre']} con ingreso S/ {v_pl_250['ingreso']} ({v_pl_250['unidades']} unidades)"
        else:
            v_txt_250 = "Ningun plato tiene ingreso menor a S/ 250."

        tk.Label(v_card2, text=v_txt_250, font=("Segoe UI", 10, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(8, 0))

        return v_frame

    def _crear_seccion_escenarios(self, v_parent):
        v_frame = tk.Frame(v_parent, bg=self.bg_main)

        v_panel_btns = tk.Frame(
            v_frame,
            bg=self.bg_card,
            padx=18,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_panel_btns.pack(fill="x", pady=(0, 10))

        tk.Label(
            v_panel_btns,
            text="5. Elige un escenario para ver el trabajo de Burbuja con Bandera",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        v_fila_btns = tk.Frame(v_panel_btns, bg=self.bg_card)
        v_fila_btns.pack(anchor="w")

        v_lbl_metricas = tk.Label(v_panel_btns, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        v_lbl_metricas.pack(anchor="w", pady=(10, 0))

        v_cuerpo = tk.Frame(v_frame, bg=self.bg_main)
        v_cuerpo.pack(fill="both", expand=True)

        v_caja_barras = tk.Frame(
            v_cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_caja_barras.pack(side="left", fill="both", expand=True, padx=(0, 8))

        v_caja_lista = tk.Frame(
            v_cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_caja_lista.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(v_caja_barras, text="Barras de Pasadas, Comparaciones e Intercambios", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        v_canvas_m = tk.Canvas(v_caja_barras, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        v_canvas_m.pack(fill="both", expand=True)

        tk.Label(v_caja_lista, text="Orden Resultante del Escenario", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        v_listbox = tk.Listbox(
            v_caja_lista,
            bg="#FFFBFD",
            fg=self.text_dark,
            selectbackground="#FAD2DC",
            selectforeground=self.text_dark,
            font=("Segoe UI", 10),
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.border_col,
        )
        v_listbox.pack(fill="both", expand=True)

        v_botones_esc = {}

        def dibujar_metricas(v_event=None):
            v_canvas_m.delete("all")
            v_w = v_canvas_m.winfo_width()
            v_h = v_canvas_m.winfo_height()
            if v_w < 120 or v_h < 120:
                return

            v_m_izq, v_m_der, v_m_sup, v_m_inf = 135, 50, 14, 18
            v_aw = max(40, v_w - v_m_izq - v_m_der)
            v_ah = max(40, v_h - v_m_sup - v_m_inf)

            v_filas = []
            for v_nom, v_d in self.escenarios.items():
                v_filas.append((f"{v_nom} - Pasadas", v_d["pasadas"], "#F48FB1"))
                v_filas.append((f"{v_nom} - Comps", v_d["comparaciones"], "#CE93D8"))
                v_filas.append((f"{v_nom} - Interc", v_d["intercambios"], "#FFAB91"))

            v_max_v = max(v_v for _, v_v, _ in v_filas) or 1
            v_paso = v_ah / len(v_filas)
            v_alto = max(10, v_paso * 0.62)

            for v_i, (v_etq, v_val, v_col) in enumerate(v_filas):
                v_yc = v_m_sup + v_paso * v_i + v_paso / 2
                v_largo = (v_val / v_max_v) * v_aw
                v_canvas_m.create_text(v_m_izq - 8, v_yc, text=v_etq, anchor="e", fill=self.text_dark, font=("Segoe UI", 8, "bold"))
                v_canvas_m.create_rectangle(v_m_izq, v_yc - v_alto / 2, v_m_izq + v_aw, v_yc + v_alto / 2, fill="#FCE4EC", outline="")
                v_canvas_m.create_rectangle(v_m_izq, v_yc - v_alto / 2, v_m_izq + v_largo, v_yc + v_alto / 2, fill=v_col, outline="")
                v_canvas_m.create_text(v_m_izq + v_largo + 6, v_yc, text=str(v_val), anchor="w", fill=self.text_dark, font=("Segoe UI", 8, "bold"))

        def seleccionar_escenario(v_nombre_esc):
            for v_k, v_b in v_botones_esc.items():
                if v_k == v_nombre_esc:
                    v_b.config(bg=self.accent_rose, fg="#FFFFFF")
                else:
                    v_b.config(bg=self.bg_soft, fg=self.text_dark)

            v_d = self.escenarios[v_nombre_esc]
            v_lbl_metricas.config(
                text=f"{v_nombre_esc}  ->  Pasadas: {v_d['pasadas']}   |   Comparaciones: {v_d['comparaciones']}   |   Intercambios: {v_d['intercambios']}"
            )
            v_listbox.delete(0, "end")
            for v_idx, v_p in enumerate(v_d["ordenado"]):
                v_listbox.insert("end", f"  #{v_idx + 1}   {v_p['nombre']}   -   S/ {v_p['ingreso']}   ({v_p['unidades']} u.)")
            dibujar_metricas()

        for v_nombre_esc in self.escenarios:
            v_b = self._crear_boton_estilizado(
                v_fila_btns,
                v_nombre_esc,
                lambda v_n=v_nombre_esc: seleccionar_escenario(v_n),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=14,
                pady=6,
            )
            v_b.pack(side="left", padx=(0, 8))
            v_botones_esc[v_nombre_esc] = v_b

        v_canvas_m.bind("<Configure>", dibujar_metricas)
        seleccionar_escenario("Original")

        return v_frame

    def _crear_seccion_interpretacion(self, v_parent):
        v_frame = tk.Frame(v_parent, bg=self.bg_main)

        v_card = tk.Frame(
            v_frame,
            bg=self.bg_card,
            padx=22,
            pady=20,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        v_card.pack(fill="both", expand=True)

        tk.Label(
            v_card,
            text="6. Interpretacion de Resultados",
            font=("Segoe UI", 13, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 12))

        v_puntos = [
            (
                "Rentabilidad vs. unidades vendidas:",
                "Sopa de quinua es el plato mas vendido (70 unidades), pero genera S/ 280. En cambio, Lomo saltado lidera en ingresos con S/ 500 (50 unidades), confirmando que vender mas unidades no siempre deja mas dinero.",
            ),
            (
                "Desempate en el ranking:",
                "En empates de ingreso (Aji de gallina y Pollo broaster con S/ 360; Chairo y Trucha frita con S/ 300), se ubica primero el plato con mayor cantidad de unidades vendidas.",
            ),
            (
                "Promedio y primer plato bajo S/ 250:",
                f"El ingreso total es S/ {self.stats['total_ingreso']} y el promedio por plato es S/ {self.stats['promedio']:.2f} ({self.stats['sobre_promedio']} platos lo superan). El primer plato del ranking con ingreso menor a S/ 250 es Tallarin saltado (S/ 210).",
            ),
            (
                "Trabajo del algoritmo con bandera:",
                "Si la lista ya viene ordenada, la bandera detiene el algoritmo en 1 sola pasada sin intercambios; si viene invertida, realiza el maximo de pasadas, comparaciones e intercambios.",
            ),
        ]

        for v_titulo, v_desc in v_puntos:
            tk.Label(v_card, text=f"- {v_titulo}", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card).pack(anchor="w", pady=(6, 2))
            tk.Label(v_card, text=v_desc, font=("Segoe UI", 10), fg=self.text_dark, bg=self.bg_card, wraplength=980, justify="left").pack(anchor="w", padx=(14, 4))

        return v_frame


if __name__ == "__main__":
    v_root = tk.Tk()
    v_app = VentanaComedorFemenina(v_root)
    v_root.mainloop()
