import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import random
import statistics
import difflib
from datetime import datetime

# Datos iniciales de ejemplo (puedes agregar, editar o borrar platos en vivo)
K_PLATOS_INICIALES = [
    ["Ceviche Clásico", 28.0, 12],   # Ingreso: 336.0
    ["Lomo Saltado", 26.0, 10],      # Ingreso: 260.0
    ["Ají de Gallina", 20.0, 12],    # Ingreso: 240.0
    ["Arroz con Pollo", 15.0, 15],   # Ingreso: 225.0
    ["Causa Rellena", 12.0, 14],     # Ingreso: 168.0
    ["Anticuchos", 22.0, 8],         # Ingreso: 176.0
]

K_POOL_PLATOS = [
    "Ceviche Clásico", "Lomo Saltado", "Ají de Gallina", "Arroz con Pollo",
    "Causa Rellena", "Anticuchos", "Rocoto Relleno", "Pachamanca", "Trucha Frita",
    "Chairo Puneño", "Cuy Chactado", "Tallarín Saltado", "Papa a la Huancaína",
    "Sopa Wantán", "Pollo a la Brasa", "Tacu Tacu", "Cau Cau", "Parihuela",
]

K_UMBRAL_DEFECTO = 250.0


# ==============================================================================
# ALGORITMOS: BURBUJA CON BANDERA (2 CRITERIOS) Y BÚSQUEDA SECUENCIAL
# ==============================================================================
def burbuja_bandera_dos_criterios(v_platos, v_frames=None):
    """
    Ordena de MAYOR a MENOR usando dos criterios:
      Criterio 1: Ingreso total (índice 3), descendente.
      Criterio 2: Unidades vendidas (índice 2), descendente (desempate).
    Si 'frames' es una lista, guarda cada comparación para animarla/explicarla:
      (copia_del_arreglo, j, hubo_intercambio, numero_de_pasada)
    Retorna: (lista_ordenada, comparaciones, intercambios, pasadas)
    """
    v_arr = [v_fila[:] for v_fila in v_platos]
    n = len(v_arr)
    v_comparaciones = 0
    v_intercambios = 0
    v_pasadas = 0

    if v_frames is not None:
        v_frames.append(([v_f[:] for v_f in v_arr], None, False, 0))

    for v_i in range(n - 1):
        v_bandera_cambio = False
        v_pasadas += 1
        for v_j in range(n - 1 - v_i):
            v_comparaciones += 1
            v_actual = (v_arr[v_j][3], v_arr[v_j][2])
            v_siguiente = (v_arr[v_j + 1][3], v_arr[v_j + 1][2])
            v_cambio = v_actual < v_siguiente

            if v_cambio:
                v_arr[v_j], v_arr[v_j + 1] = v_arr[v_j + 1], v_arr[v_j]
                v_intercambios += 1
                v_bandera_cambio = True

            if v_frames is not None:
                v_frames.append(([v_f[:] for v_f in v_arr], v_j, v_cambio, v_pasadas))

        if not v_bandera_cambio:
            break

    return v_arr, v_comparaciones, v_intercambios, v_pasadas


def busqueda_secuencial_nombre(v_ranking, v_nombre_buscado):
    """Retorna: (puesto_1_based_o_None, plato_o_None, pasos_recorridos)"""
    v_objetivo = v_nombre_buscado.strip().lower()
    v_pasos = 0
    for v_idx, v_plato in enumerate(v_ranking):
        v_pasos += 1
        if v_plato[0].strip().lower() == v_objetivo:
            return v_idx + 1, v_plato, v_pasos
    return None, None, v_pasos


def busqueda_secuencial_primer_menor_umbral(v_ranking, v_umbral=250.0):
    """Primer plato del ranking con ingreso < umbral. Retorna (puesto, plato, pasos)"""
    v_pasos = 0
    for v_idx, v_plato in enumerate(v_ranking):
        v_pasos += 1
        if v_plato[3] < v_umbral:
            return v_idx + 1, v_plato, v_pasos
    return None, None, v_pasos


def busqueda_secuencial_todos_menor_umbral(v_ranking, v_umbral=250.0):
    """Todos los platos con ingreso < umbral. Retorna (lista_de_(puesto, plato), pasos)"""
    v_encontrados = []
    v_pasos = 0
    for v_idx, v_plato in enumerate(v_ranking):
        v_pasos += 1
        if v_plato[3] < v_umbral:
            v_encontrados.append((v_idx + 1, v_plato))
    return v_encontrados, v_pasos


# ==============================================================================
# TOOLTIP SENCILLO
# ==============================================================================
class Tooltip:
    def __init__(self, v_widget, v_texto):
        self.widget = v_widget
        self.texto = v_texto
        self.tip = None
        v_widget.bind("<Enter>", self.mostrar, add="+")
        v_widget.bind("<Leave>", self.ocultar, add="+")

    def mostrar(self, _=None):
        if self.tip:
            return
        v_x = self.widget.winfo_rootx() + 10
        v_y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{v_x}+{v_y}")
        tk.Label(self.tip, text=self.texto, bg="#FDE68A", fg="#1E1B4B",
                 font=("Segoe UI", 8), padx=6, pady=2, relief="solid", bd=1).pack()

    def ocultar(self, _=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None


# ==============================================================================
# INTERFAZ GRÁFICA DINÁMICA (TONOS AZULES Y MORADOS)
# ==============================================================================
class AppRankingPlatosDinamico:
    def __init__(self, v_root):
        self.root = v_root
        self.root.title("Ranking de Platos Dinámico PRO - Burbuja con Bandera & Búsqueda")
        self.root.geometry("1300x840")
        self.root.minsize(1100, 740)

        # Paleta Azul y Morado
        self.c_bg = "#0E0B24"
        self.c_panel = "#1A153E"
        self.c_card = "#251E54"
        self.c_header = "#3B0764"
        self.c_btn_morado = "#7C3AED"
        self.c_btn_azul = "#2563EB"
        self.c_btn_rosa = "#DB2777"
        self.c_btn_gris = "#4338CA"
        self.c_lavanda = "#C4B5FD"
        self.c_celeste = "#7DD3FC"
        self.c_texto = "#F8FAFC"

        self.platos_base = [v_fila[:] for v_fila in K_PLATOS_INICIALES]
        self.historial = []            # pila para deshacer
        self.resaltados = set()        # puestos resaltados
        self.umbral_actual = K_UMBRAL_DEFECTO
        self.frames = []
        self.original = []
        self.anim_data = None
        self.anim_hl = None
        self.anim_job = None
        self.anim_i = 0
        self.animando = False
        self.barras = []
        self.reporte_plano = ""

        self.var_umbral = tk.StringVar(value="250")
        self.var_filtro = tk.StringVar()
        self.var_metrica = tk.StringVar(value="ingreso")
        self.var_vel = tk.IntVar(value=450)

        self.construir_menu()
        self.construir_ui()
        self.configurar_atajos()
        self.recalcular_todo()
        self.actualizar_reloj()
        self.status("Listo ✨ Agrega platos, ordena y busca. (Ayuda → Atajos de teclado)")

    # ------------------------------------------------------------------ utilidades UI
    def boton(self, v_parent, v_texto, v_color, v_comando, v_tip=None, **v_kw):
        v_b = tk.Button(v_parent, text=v_texto, bg=v_color, fg="white", activebackground=self.c_lavanda,
                      activeforeground="#1E1B4B", font=("Segoe UI", 9, "bold"), relief="flat",
                      padx=v_kw.pop("padx", 10), pady=v_kw.pop("pady", 4), cursor="hand2",
                      command=v_comando, **v_kw)
        if v_tip:
            Tooltip(v_b, v_tip)
        return v_b

    def status(self, v_texto):
        self.lbl_status.config(text=v_texto)

    def actualizar_reloj(self):
        self.lbl_reloj.config(text=datetime.now().strftime("📅 %d/%m/%Y  🕒 %H:%M:%S"))
        self.root.after(1000, self.actualizar_reloj)

    def crear_texto(self, v_parent):
        v_marco = tk.Frame(v_parent, bg=self.c_card)
        v_sb = tk.Scrollbar(v_marco)
        v_sb.pack(side="right", fill="y")
        v_txt = tk.Text(v_marco, bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9.5), wrap="word",
                      relief="flat", padx=10, pady=8, yscrollcommand=v_sb.set, state="disabled")
        v_txt.pack(side="left", fill="both", expand=True)
        v_sb.config(command=v_txt.yview)
        v_txt.tag_configure("h", foreground=self.c_lavanda, font=("Segoe UI", 10.5, "bold"))
        v_txt.tag_configure("ok", foreground="#86EFAC")
        v_txt.tag_configure("warn", foreground="#F9A8D4")
        v_txt.tag_configure("info", foreground=self.c_celeste)
        v_txt.tag_configure("dim", foreground="#94A3B8", font=("Segoe UI", 8.5, "italic"))
        v_txt.tag_configure("n", foreground=self.c_texto)
        return v_marco, v_txt

    def escribir(self, v_txt, v_partes):
        v_txt.config(state="normal")
        v_txt.delete("1.0", tk.END)
        for v_contenido, v_tag in v_partes:
            v_txt.insert(tk.END, v_contenido, v_tag)
        v_txt.config(state="disabled")

    # ------------------------------------------------------------------ menú
    def construir_menu(self):
        v_barra = tk.Menu(self.root)
        v_m_arch = tk.Menu(v_barra, tearoff=0)
        v_m_arch.add_command(label="📂 Importar CSV…", command=self.importar_csv)
        v_m_arch.add_command(label="💾 Exportar ranking a CSV…  (Ctrl+S)", command=self.exportar_csv)
        v_m_arch.add_command(label="📝 Exportar reporte a TXT…", command=self.exportar_reporte)
        v_m_arch.add_separator()
        v_m_arch.add_command(label="Salir", command=self.root.destroy)
        v_barra.add_cascade(label="Archivo", menu=v_m_arch)

        v_m_edit = tk.Menu(v_barra, tearoff=0)
        v_m_edit.add_command(label="↶ Deshacer  (Ctrl+Z)", command=self.deshacer)
        v_m_edit.add_command(label="🎲 Datos aleatorios  (Ctrl+R)", command=self.datos_aleatorios)
        v_m_edit.add_command(label="↺ Restaurar ejemplo  (F5)", command=self.restaurar_ejemplo)
        v_barra.add_cascade(label="Edición", menu=v_m_edit)

        v_m_ayuda = tk.Menu(v_barra, tearoff=0)
        v_m_ayuda.add_command(label="⌨️ Atajos de teclado", command=self.mostrar_atajos)
        v_m_ayuda.add_command(label="ℹ️ Acerca del algoritmo", command=self.mostrar_acerca)
        v_barra.add_cascade(label="Ayuda", menu=v_m_ayuda)
        self.root.config(menu=v_barra)

    def mostrar_atajos(self):
        messagebox.showinfo(
            "Atajos de teclado",
            "Enter (en formulario)  →  Guardar / Añadir\n"
            "Enter (en búsqueda)  →  Buscar plato\n"
            "Supr  →  Eliminar plato(s) seleccionado(s)\n"
            "Ctrl+Z  →  Deshacer\n"
            "Ctrl+S  →  Exportar CSV\n"
            "Ctrl+R  →  Datos aleatorios\n"
            "F5  →  Restaurar ejemplo\n"
            "Esc  →  Limpiar resaltado y campos\n"
            "Doble clic en fila  →  Resaltar en el gráfico\n"
            "Clic derecho en fila  →  Menú contextual\n"
            "Clic en una barra  →  Resalta ese plato"
        )

    def mostrar_acerca(self):
        messagebox.showinfo(
            "Burbuja con bandera",
            "Burbuja con bandera compara pares adyacentes y los intercambia si están\n"
            "en el orden incorrecto. Si en una pasada NO hubo intercambios, la bandera\n"
            "queda en falso y el algoritmo se detiene antes.\n\n"
            "Criterios (de mayor a menor):\n  1° Ingreso total (precio × unidades)\n  2° Unidades vendidas (desempate)\n\n"
            "Mejor caso: n-1 comparaciones, 0 intercambios, 1 pasada.\n"
            "Peor caso: n(n-1)/2 comparaciones e intercambios."
        )

    # ------------------------------------------------------------------ construcción
    def construir_ui(self):
        # Encabezado
        v_header = tk.Frame(self.root, bg=self.c_header, pady=10, padx=20)
        v_header.pack(fill="x")
        tk.Label(
            v_header,
            text="🍽️ RANKING DINÁMICO DE PLATOS • BURBUJA CON BANDERA & BÚSQUEDA SECUENCIAL",
            font=("Segoe UI", 14, "bold"), bg=self.c_header, fg="#F3E8FF"
        ).pack(side="left")

        # Barra de herramientas
        v_tools = tk.Frame(self.root, bg=self.c_panel, padx=14, pady=6)
        v_tools.pack(fill="x")
        for v_texto, v_color, v_cmd, v_tip in [
            ("↶ Deshacer", self.c_btn_gris, self.deshacer, "Revierte el último cambio (Ctrl+Z)"),
            ("↺ Restaurar", "#4C1D95", self.restaurar_ejemplo, "Vuelve a los 6 platos de ejemplo (F5)"),
            ("🎲 Aleatorio", self.c_btn_morado, self.datos_aleatorios, "Genera platos y ventas al azar (Ctrl+R)"),
            ("📂 Importar CSV", self.c_btn_azul, self.importar_csv, "Columnas: Plato, Precio, Unidades"),
            ("💾 Exportar CSV", self.c_btn_azul, self.exportar_csv, "Guarda el ranking actual (Ctrl+S)"),
            ("📝 Exportar reporte", self.c_btn_morado, self.exportar_reporte, "Guarda el reporte completo en .txt"),
            ("🧹 Limpiar resaltado", self.c_btn_rosa, self.limpiar_resaltado, "Quita los resaltados (Esc)"),
        ]:
            self.boton(v_tools, v_texto, v_color, v_cmd, v_tip).pack(side="left", padx=(0, 6))

        # Barra de estado (abajo)
        v_barra = tk.Frame(self.root, bg=self.c_header, padx=12, pady=4)
        v_barra.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(v_barra, text="", bg=self.c_header, fg="#F3E8FF", font=("Segoe UI", 9), anchor="w")
        self.lbl_status.pack(side="left", fill="x", expand=True)
        self.lbl_reloj = tk.Label(v_barra, text="", bg=self.c_header, fg=self.c_celeste, font=("Segoe UI", 9, "bold"))
        self.lbl_reloj.pack(side="right")

        # Cuerpo principal
        v_main = tk.Frame(self.root, bg=self.c_bg, padx=14, pady=12)
        v_main.pack(fill="both", expand=True)

        v_left = tk.Frame(v_main, bg=self.c_bg)
        v_left.pack(side="left", fill="both", expand=True, padx=(0, 10))

        v_right = tk.Frame(v_main, bg=self.c_panel, padx=12, pady=12, width=500)
        v_right.pack(side="right", fill="both")
        v_right.pack_propagate(False)

        self.construir_formulario(v_left)
        self.construir_tabla(v_left)
        self.construir_grafico(v_left)
        self.construir_panel_derecho(v_right)

    def construir_formulario(self, v_left):
        v_form_box = tk.LabelFrame(
            v_left, text=" ➕ Gestión Dinámica de Platos (Agregar / Actualizar / Eliminar) ",
            font=("Segoe UI", 10, "bold"), bg=self.c_panel, fg=self.c_celeste,
            bd=1, relief="solid", padx=10, pady=8)
        v_form_box.pack(fill="x", pady=(0, 8))

        def lbl(v_txt, v_c):
            tk.Label(v_form_box, text=v_txt, bg=self.c_panel, fg=self.c_texto,
                     font=("Segoe UI", 9)).grid(row=0, column=v_c, padx=(0, 4))

        def ent(v_w, v_c):
            v_e = tk.Entry(v_form_box, width=v_w, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9))
            v_e.grid(row=0, column=v_c, padx=(0, 10))
            v_e.bind("<Return>", lambda v_ev: self.guardar_plato())
            return v_e

        lbl("Plato:", 0); self.ent_nombre = ent(18, 1)
        lbl("Precio (S/):", 2); self.ent_precio = ent(8, 3)
        lbl("Unidades:", 4); self.ent_unidades = ent(8, 5)

        self.boton(v_form_box, "Guardar / Añadir", self.c_btn_morado, self.guardar_plato,
                   "Si el plato ya existe, lo actualiza", padx=8, pady=3).grid(row=0, column=6, padx=(0, 5))
        self.boton(v_form_box, "Eliminar Sel.", self.c_btn_azul, self.eliminar_seleccionado,
                   "Elimina los platos seleccionados (Supr)", padx=8, pady=3).grid(row=0, column=7, padx=(0, 5))
        self.boton(v_form_box, "✖ Campos", self.c_btn_gris, self.limpiar_campos,
                   "Vacía el formulario", padx=8, pady=3).grid(row=0, column=8)

    def construir_tabla(self, v_left):
        v_fila_titulo = tk.Frame(v_left, bg=self.c_bg)
        v_fila_titulo.pack(fill="x", pady=(2, 4))
        tk.Label(
            v_fila_titulo,
            text="🏆 Ranking (1° Ingreso ↓ | 2° Unidades ↓)",
            font=("Segoe UI", 10.5, "bold"), bg=self.c_bg, fg=self.c_lavanda
        ).pack(side="left")

        v_ent_f = tk.Entry(v_fila_titulo, textvariable=self.var_filtro, width=18, bg=self.c_panel, fg="white",
                         insertbackground="white", font=("Segoe UI", 9))
        v_ent_f.pack(side="right")
        tk.Label(v_fila_titulo, text="🔍 Filtrar:", bg=self.c_bg, fg=self.c_celeste,
                 font=("Segoe UI", 9)).pack(side="right", padx=(0, 4))
        self.var_filtro.trace_add("write", lambda *v_a: self.actualizar_tabla())

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("MoradoAzul.Treeview", background=self.c_panel, foreground=self.c_texto,
                        fieldbackground=self.c_panel, rowheight=26, font=("Segoe UI", 9.5))
        style.configure("MoradoAzul.Treeview.Heading", background="#4C1D95", foreground="#F3E8FF",
                        font=("Segoe UI", 9.5, "bold"))
        style.map("MoradoAzul.Treeview", background=[("selected", "#6D28D9")])
        style.configure("TNotebook", background=self.c_panel, borderwidth=0)
        style.configure("TNotebook.Tab", background="#312E81", foreground="#E0E7FF",
                        padding=(10, 4), font=("Segoe UI", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", self.c_btn_morado)])

        v_cont = tk.Frame(v_left, bg=self.c_bg)
        v_cont.pack(fill="x", pady=(0, 8))
        v_cols = ("Puesto", "Plato", "Precio (S/)", "Unidades", "Ingreso (S/)", "% Total", "vs Promedio")
        self.tree = ttk.Treeview(v_cont, columns=v_cols, show="headings", height=7,
                                 style="MoradoAzul.Treeview", selectmode="extended")
        v_anchos = [80, 150, 85, 75, 95, 70, 105]
        for v_col, v_w in zip(v_cols, v_anchos):
            self.tree.heading(v_col, text=v_col)
            self.tree.column(v_col, anchor="center" if v_col != "Plato" else "w", width=v_w)
        v_sb = ttk.Scrollbar(v_cont, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_sb.set)
        self.tree.pack(side="left", fill="x", expand=True)
        v_sb.pack(side="right", fill="y")

        self.tree.tag_configure("destacado", background="#5B21B6", foreground="#FFFBEB")
        self.tree.tag_configure("bajo_umbral", background="#1E3A8A", foreground="#E0F2FE")
        self.tree.tag_configure("podio", foreground="#FDE68A")
        self.tree.bind("<<TreeviewSelect>>", self.on_select_fila)
        self.tree.bind("<Delete>", lambda v_e: self.eliminar_seleccionado())
        self.tree.bind("<Double-1>", self.doble_clic_fila)
        self.tree.bind("<Button-3>", self.menu_contextual)
        self.tree.bind("<Button-2>", self.menu_contextual)

        self.menu_ctx = tk.Menu(self.root, tearoff=0)
        self.menu_ctx.add_command(label="✏️ Cargar en el formulario", command=self.ctx_cargar)
        self.menu_ctx.add_command(label="⭐ Resaltar en el gráfico", command=self.ctx_resaltar)
        self.menu_ctx.add_command(label="📋 Copiar nombre", command=self.ctx_copiar)
        self.menu_ctx.add_separator()
        self.menu_ctx.add_command(label="🗑️ Eliminar", command=self.eliminar_seleccionado)

    def construir_grafico(self, v_left):
        v_fila = tk.Frame(v_left, bg=self.c_bg)
        v_fila.pack(fill="x", pady=(0, 4))
        tk.Label(v_fila, text="📊 Gráfico dinámico", font=("Segoe UI", 10, "bold"),
                 bg=self.c_bg, fg=self.c_celeste).pack(side="left")
        for v_texto, v_valor in [("Ingreso (S/)", "ingreso"), ("Unidades", "unidades")]:
            tk.Radiobutton(v_fila, text=v_texto, value=v_valor, variable=self.var_metrica, bg=self.c_bg,
                           fg=self.c_texto, selectcolor=self.c_card, activebackground=self.c_bg,
                           activeforeground=self.c_lavanda, font=("Segoe UI", 9),
                           command=self.dibujar_grafico).pack(side="left", padx=(10, 0))
        tk.Label(v_fila, text="Línea rosa = promedio | Celeste = umbral | Azul ≥ umbral | Morado < umbral",
                 bg=self.c_bg, fg="#94A3B8", font=("Segoe UI", 8)).pack(side="right")

        self.canvas = tk.Canvas(v_left, bg=self.c_panel, height=250, highlightthickness=1,
                                highlightbackground="#6D28D9")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda v_e: self.dibujar_grafico())
        self.canvas.bind("<Button-1>", self.click_grafico)

    def construir_panel_derecho(self, v_right):
        # ---- búsqueda
        v_search_box = tk.Frame(v_right, bg=self.c_card, padx=10, pady=10)
        v_search_box.pack(fill="x", pady=(0, 8))
        tk.Label(v_search_box, text="🔎 Búsqueda Secuencial en Vivo", font=("Segoe UI", 10, "bold"),
                 bg=self.c_card, fg="#EDE9FE").pack(anchor="w")

        v_row_b = tk.Frame(v_search_box, bg=self.c_card)
        v_row_b.pack(fill="x", pady=(6, 0))
        self.ent_buscar = tk.Entry(v_row_b, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9.5))
        self.ent_buscar.insert(0, "Ceviche Clásico")
        self.ent_buscar.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.ent_buscar.bind("<Return>", lambda v_e: self.buscar_plato_interactivo())
        self.boton(v_row_b, "Buscar plato", self.c_btn_morado, self.buscar_plato_interactivo,
                   "Búsqueda secuencial por nombre (Enter)", padx=8).pack(side="left")

        v_row_u = tk.Frame(v_search_box, bg=self.c_card)
        v_row_u.pack(fill="x", pady=(8, 0))
        tk.Label(v_row_u, text="Umbral S/", bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9)).pack(side="left")
        v_e_u = tk.Entry(v_row_u, textvariable=self.var_umbral, width=7, bg=self.c_bg, fg="white",
                       insertbackground="white", font=("Segoe UI", 9.5), justify="center")
        v_e_u.pack(side="left", padx=(4, 6))
        v_e_u.bind("<Return>", lambda v_e: self.aplicar_umbral())
        self.boton(v_row_u, "Aplicar", self.c_btn_gris, self.aplicar_umbral,
                   "Cambia el umbral en todo el reporte y el gráfico", padx=6, pady=2).pack(side="left", padx=(0, 6))
        self.boton(v_row_u, "1° < umbral", self.c_btn_azul, self.buscar_menor_umbral_interactivo,
                   "Primer plato del ranking bajo el umbral", padx=6, pady=2).pack(side="left", padx=(0, 4))
        self.boton(v_row_u, "Todos < umbral", self.c_btn_rosa, self.buscar_todos_menor_umbral,
                   "Recorre todo el ranking y marca los que no llegan", padx=6, pady=2).pack(side="left")

        self.lbl_busqueda_vivo = tk.Label(v_search_box, text="Listo para buscar en el ranking ordenado.",
                                          font=("Segoe UI", 9), bg=self.c_card, fg=self.c_celeste,
                                          wraplength=450, justify="left")
        self.lbl_busqueda_vivo.pack(anchor="w", pady=(8, 0))

        # ---- pestañas
        self.nb = ttk.Notebook(v_right)
        self.nb.pack(fill="both", expand=True)
        v_f1, self.txt_reporte = self.crear_texto(self.nb)
        v_f2, self.txt_traza = self.crear_texto(self.nb)
        v_f3, self.txt_stats = self.crear_texto(self.nb)
        self.nb.add(v_f1, text="📋 Reporte")
        self.nb.add(v_f2, text="🫧 Paso a paso")
        self.nb.add(v_f3, text="📈 Estadísticas")
        self.tab_traza = v_f2

        # ---- controles de animación y copia
        v_ctrl = tk.Frame(v_right, bg=self.c_panel, pady=8)
        v_ctrl.pack(fill="x")
        self.btn_anim = self.boton(v_ctrl, "▶ Animar burbuja", self.c_btn_morado, self.toggle_animacion,
                                   "Muestra cada comparación sobre el gráfico (con los datos sin ordenar)")
        self.btn_anim.pack(side="left")
        tk.Label(v_ctrl, text="  Velocidad:", bg=self.c_panel, fg=self.c_texto, font=("Segoe UI", 8)).pack(side="left")
        tk.Scale(v_ctrl, from_=900, to=80, orient="horizontal", variable=self.var_vel, showvalue=False,
                 length=90, bg=self.c_panel, fg=self.c_texto, troughcolor=self.c_card,
                 highlightthickness=0, bd=0).pack(side="left", padx=(2, 6))
        self.boton(v_ctrl, "📋 Copiar", self.c_btn_azul, self.copiar_reporte,
                   "Copia el reporte al portapapeles", padx=8).pack(side="right")

    # ------------------------------------------------------------------ atajos
    def configurar_atajos(self):
        self.root.bind("<Control-z>", lambda v_e: self.deshacer())
        self.root.bind("<Control-s>", lambda v_e: self.exportar_csv())
        self.root.bind("<Control-r>", lambda v_e: self.datos_aleatorios())
        self.root.bind("<F5>", lambda v_e: self.restaurar_ejemplo())
        self.root.bind("<Escape>", lambda v_e: (self.limpiar_resaltado(), self.limpiar_campos()))

    # ------------------------------------------------------------------ datos / edición
    def push_undo(self):
        self.historial.append([v_f[:] for v_f in self.platos_base])
        if len(self.historial) > 50:
            self.historial.pop(0)

    def deshacer(self):
        if not self.historial:
            self.status("ℹ️ No hay nada que deshacer.")
            return
        self.platos_base = self.historial.pop()
        self.resaltados = set()
        self.recalcular_todo()
        self.status("↶ Último cambio revertido.")

    def guardar_plato(self):
        v_nombre = self.ent_nombre.get().strip()
        if not v_nombre:
            messagebox.showwarning("Dato faltante", "Escribe el nombre del plato.")
            return
        try:
            v_precio = float(self.ent_precio.get().replace(",", "."))
            v_unidades = int(self.ent_unidades.get())
            if v_precio <= 0 or v_unidades < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error de formato", "Ingresa un precio mayor a 0 y unidades enteras (>= 0).")
            return

        self.push_undo()
        v_actualizado = False
        for v_fila in self.platos_base:
            if v_fila[0].lower() == v_nombre.lower():
                v_fila[0], v_fila[1], v_fila[2] = v_nombre, v_precio, v_unidades
                v_actualizado = True
                break
        if not v_actualizado:
            self.platos_base.append([v_nombre, v_precio, v_unidades])

        self.limpiar_campos()
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"{'✏️ Plato actualizado' if v_actualizado else '➕ Plato añadido'}: {v_nombre}")

    def limpiar_campos(self):
        for v_e in (self.ent_nombre, self.ent_precio, self.ent_unidades):
            v_e.delete(0, tk.END)

    def nombres_seleccionados(self):
        return [self.tree.item(v_s, "values")[1] for v_s in self.tree.selection()]

    def eliminar_seleccionado(self):
        v_nombres = self.nombres_seleccionados()
        if not v_nombres:
            messagebox.showinfo("Sin selección", "Selecciona un plato de la tabla para eliminarlo.")
            return
        v_restantes = [v_p for v_p in self.platos_base if v_p[0] not in v_nombres]
        if not v_restantes:
            messagebox.showwarning("Mínimo requerido", "Debe quedar al menos 1 plato en el ranking.")
            return
        if len(v_nombres) > 1 and not messagebox.askyesno("Confirmar", f"¿Eliminar {len(v_nombres)} platos?"):
            return
        self.push_undo()
        self.platos_base = v_restantes
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🗑️ Eliminado(s): {', '.join(v_nombres)}")

    def restaurar_ejemplo(self):
        self.push_undo()
        self.platos_base = [v_fila[:] for v_fila in K_PLATOS_INICIALES]
        self.resaltados = set()
        self.var_umbral.set("250")
        self.recalcular_todo()
        self.lbl_busqueda_vivo.config(text="Datos restaurados al ejemplo inicial.")
        self.status("↺ Ejemplo restaurado.")

    def datos_aleatorios(self):
        self.push_undo()
        v_k = random.randint(6, 9)
        v_nombres = random.sample(K_POOL_PLATOS, v_k)
        self.platos_base = [
            [n, round(random.randint(16, 80) / 2, 1), random.randint(3, 25)] for n in v_nombres
        ]
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎲 Se generaron {v_k} platos al azar.")

    def importar_csv(self):
        v_ruta = filedialog.askopenfilename(title="Importar platos", filetypes=[("CSV", "*.csv"), ("Todos", "*.*")])
        if not v_ruta:
            return
        try:
            with open(v_ruta, newline="", encoding="utf-8-sig") as v_f:
                v_muestra = v_f.read(2048)
                v_f.seek(0)
                try:
                    v_dialecto = csv.Sniffer().sniff(v_muestra, delimiters=",;\t")
                except csv.Error:
                    v_dialecto = csv.excel
                v_nuevos = []
                for v_fila in csv.reader(v_f, v_dialecto):
                    if len(v_fila) < 3:
                        continue
                    try:
                        v_nuevos.append([v_fila[0].strip(), float(v_fila[1].replace(",", ".")), int(float(v_fila[2]))])
                    except ValueError:
                        continue  # encabezado u fila inválida
            if not v_nuevos:
                messagebox.showwarning("Importar", "No se encontraron filas válidas (Plato, Precio, Unidades).")
                return
            v_resp = messagebox.askyesnocancel("Importar", f"Se leyeron {len(v_nuevos)} platos.\n\n"
                                             "Sí = reemplazar los actuales\nNo = agregarlos a los actuales")
            if v_resp is None:
                return
            self.push_undo()
            if v_resp:
                self.platos_base = v_nuevos
            else:
                v_existentes = {v_p[0].lower(): v_p for v_p in self.platos_base}
                for n in v_nuevos:
                    if n[0].lower() in v_existentes:
                        v_existentes[n[0].lower()][1:] = n[1:]
                    else:
                        self.platos_base.append(n)
            self.resaltados = set()
            self.recalcular_todo()
            self.status(f"📂 Importados {len(v_nuevos)} platos desde {v_ruta.split('/')[-1]}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{err}")

    def exportar_csv(self):
        v_ruta = filedialog.asksaveasfilename(title="Exportar ranking", defaultextension=".csv",
                                            initialfile="ranking_platos.csv", filetypes=[("CSV", "*.csv")])
        if not v_ruta:
            return
        try:
            with open(v_ruta, "w", newline="", encoding="utf-8-sig") as v_f:
                v_w = csv.writer(v_f)
                v_w.writerow(["Puesto", "Plato", "Precio", "Unidades", "Ingreso"])
                for v_i, v_p in enumerate(self.ranking, 1):
                    v_w.writerow([v_i, v_p[0], f"{v_p[1]:.2f}", v_p[2], f"{v_p[3]:.2f}"])
            self.status(f"💾 Ranking exportado: {v_ruta}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def exportar_reporte(self):
        v_ruta = filedialog.asksaveasfilename(title="Exportar reporte", defaultextension=".txt",
                                            initialfile="reporte_ranking.txt", filetypes=[("Texto", "*.txt")])
        if not v_ruta:
            return
        try:
            with open(v_ruta, "w", encoding="utf-8") as v_f:
                v_f.write(self.reporte_plano)
            self.status(f"📝 Reporte exportado: {v_ruta}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def copiar_reporte(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.reporte_plano)
        self.status("📋 Reporte copiado al portapapeles.")

    # ------------------------------------------------------------------ selección / menú contextual
    def on_select_fila(self, v_event):
        v_sel = self.tree.selection()
        if not v_sel:
            return
        v_nombre = self.tree.item(v_sel[0], "values")[1]
        for v_p in self.platos_base:
            if v_p[0] == v_nombre:
                self.limpiar_campos()
                self.ent_nombre.insert(0, v_p[0])
                self.ent_precio.insert(0, str(v_p[1]))
                self.ent_unidades.insert(0, str(v_p[2]))
                break

    def doble_clic_fila(self, v_event):
        v_item = self.tree.identify_row(v_event.y)
        if v_item:
            self.resaltados = {int(v_item)}
            self.actualizar_tabla()
            self.dibujar_grafico()

    def menu_contextual(self, v_event):
        v_item = self.tree.identify_row(v_event.y)
        if v_item:
            if v_item not in self.tree.selection():
                self.tree.selection_set(v_item)
            self.menu_ctx.tk_popup(v_event.x_root, v_event.y_root)

    def ctx_cargar(self):
        self.on_select_fila(None)
        self.ent_nombre.focus_set()

    def ctx_resaltar(self):
        self.resaltados = {int(v_s) for v_s in self.tree.selection()}
        self.actualizar_tabla()
        self.dibujar_grafico()

    def ctx_copiar(self):
        v_nombres = self.nombres_seleccionados()
        if v_nombres:
            self.root.clipboard_clear()
            self.root.clipboard_append(v_nombres[0])
            self.status(f"📋 Copiado: {v_nombres[0]}")

    def limpiar_resaltado(self):
        self.resaltados = set()
        self.actualizar_tabla()
        self.dibujar_grafico()
        self.status("🧹 Resaltado limpiado.")

    # ------------------------------------------------------------------ umbral
    def aplicar_umbral(self):
        try:
            v_u = float(self.var_umbral.get().replace(",", "."))
            if v_u < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Umbral inválido", "Ingresa un número mayor o igual a 0.")
            self.var_umbral.set(f"{self.umbral_actual:g}")
            return
        self.umbral_actual = v_u
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎯 Umbral actualizado a S/ {v_u:.2f}")

    # ------------------------------------------------------------------ cálculo principal
    def recalcular_todo(self):
        self.detener_animacion(silencioso=True)

        # 1. Ingreso de cada plato: [nombre, precio, unidades, ingreso]
        self.original = [[n, v_pr, v_un, round(v_pr * v_un, 2)] for n, v_pr, v_un in self.platos_base]

        # 2. Burbuja con bandera (2 criterios), guardando los pasos
        self.frames = []
        self.ranking, self.comp, self.inter, self.pas = burbuja_bandera_dos_criterios(self.original, self.frames)

        # 3. Métricas generales
        n = len(self.ranking)
        self.ingreso_total = sum(v_p[3] for v_p in self.ranking)
        self.promedio = self.ingreso_total / n
        self.num_sobre_prom = sum(1 for v_p in self.ranking if v_p[3] > self.promedio)
        self.unidades_totales = sum(v_p[2] for v_p in self.ranking)
        self.mas_vendido = max(self.ranking, key=lambda v_x: v_x[2])

        # 4. Búsquedas secuenciales
        v_u = self.umbral_actual
        self.ejemplo_existente = self.ranking[0][0]
        self.p_ex, self.d_ex, self.pas_ex = busqueda_secuencial_nombre(self.ranking, self.ejemplo_existente)
        self.p_no, _, self.pas_no = busqueda_secuencial_nombre(self.ranking, "Plato Inexistente XYZ")
        self.p_u, self.d_u, self.pas_u = busqueda_secuencial_primer_menor_umbral(self.ranking, v_u)
        self.lista_u, _ = busqueda_secuencial_todos_menor_umbral(self.ranking, v_u)

        # 5. Escenarios extra: ya ordenado e invertido
        _, self.comp_ord, self.inter_ord, self.pas_ord = burbuja_bandera_dos_criterios(self.ranking)
        _, self.comp_inv, self.inter_inv, self.pas_inv = burbuja_bandera_dos_criterios(self.ranking[::-1])

        self.actualizar_tabla()
        self.actualizar_reporte()
        self.actualizar_traza()
        self.actualizar_estadisticas()
        self.dibujar_grafico()
        self.status(f"✅ {n} platos | Ingreso total S/ {self.ingreso_total:.2f} | "
                    f"{self.comp} comparaciones, {self.inter} intercambios, {self.pas} pasadas")

    # ------------------------------------------------------------------ tabla
    def actualizar_tabla(self):
        for v_item in self.tree.get_children():
            self.tree.delete(v_item)

        v_filtro = self.var_filtro.get().strip().lower()
        v_medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for v_idx, v_p in enumerate(self.ranking, start=1):
            if v_filtro and v_filtro not in v_p[0].lower():
                continue
            v_dif = v_p[3] - self.promedio
            v_txt_dif = f"+S/{v_dif:.2f}" if v_dif >= 0 else f"-S/{abs(v_dif):.2f}"
            v_pct = v_p[3] / self.ingreso_total * 100 if self.ingreso_total else 0
            tags = ()
            if v_idx in self.resaltados:
                tags = ("destacado",)
            elif v_p[3] < self.umbral_actual:
                tags = ("bajo_umbral",)
            elif v_idx <= 3:
                tags = ("podio",)

            self.tree.insert(
                "", "end", iid=str(v_idx),
                values=(f"{v_medallas.get(v_idx, '')} #{v_idx}".strip(), v_p[0], f"S/ {v_p[1]:.2f}", v_p[2],
                        f"S/ {v_p[3]:.2f}", f"{v_pct:.1f}%", v_txt_dif),
                tags=tags)

    # ------------------------------------------------------------------ reporte
    def actualizar_reporte(self):
        n = len(self.ranking)
        v_u = self.umbral_actual
        v_R = []

        def h(v_t):
            v_R.append(("\n" + v_t + "\n", "h"))

        def l(v_t, v_tag="n"):
            v_R.append(("   " + v_t + "\n", v_tag))

        v_R.append((f"Reporte generado: {datetime.now():%d/%m/%Y %H:%M:%S}  |  Umbral: S/ {v_u:.2f}\n", "dim"))

        h("1️⃣ INGRESO POR PLATO (Precio × Unidades)")
        for v_p in self.ranking:
            l(f"• {v_p[0]}: S/ {v_p[1]:.2f} × {v_p[2]} = S/ {v_p[3]:.2f}")

        h("2️⃣ RANKING CON BURBUJA CON BANDERA (2 criterios)")
        l("Criterio 1: mayor ingreso (S/) | Criterio 2: más unidades vendidas.", "dim")
        v_medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for v_i, v_p in enumerate(self.ranking, 1):
            l(f"{v_medallas.get(v_i, '  ')} #{v_i}  {v_p[0]} — S/ {v_p[3]:.2f} ({v_p[2]} u)")

        h("3️⃣ RESUMEN DE VENTAS")
        l(f"• Ingreso total: S/ {self.ingreso_total:.2f}")
        l(f"• Ingreso promedio por plato: S/ {self.promedio:.2f}")
        l(f"• Platos que superan el promedio: {self.num_sobre_prom} de {n}")
        l(f"• Unidades totales vendidas: {self.unidades_totales}")
        l(f"• Plato más vendido: {self.mas_vendido[0]} ({self.mas_vendido[2]} unidades)")

        h("4️⃣ BÚSQUEDA SECUENCIAL")
        l(f"• (a) Existe ('{self.d_ex[0]}'): Puesto #{self.p_ex} ({self.pas_ex} comparaciones)", "ok")
        l(f"• (a) No existe ('Plato Inexistente XYZ'): No encontrado ({self.pas_no} comparaciones)", "warn")
        if self.d_u:
            l(f"• (b) 1° con ingreso < S/ {v_u:.2f}: Puesto #{self.p_u} — {self.d_u[0]} "
              f"(S/ {self.d_u[3]:.2f}, en {self.pas_u} pasos)", "info")
            l(f"• Total de platos bajo el umbral: {len(self.lista_u)} de {n}")
        else:
            l(f"• (b) Ningún plato tiene ingreso < S/ {v_u:.2f} (revisados {self.pas_u})", "info")

        h("5️⃣ TRABAJO DEL ALGORITMO Y ESCENARIOS EXTRA")
        l(f"• Caso original: {self.comp} comp. | {self.inter} interc. | {self.pas} pasadas")
        l(f"• Ya ordenado:   {self.comp_ord} comp. | {self.inter_ord} interc. | {self.pas_ord} pasadas")
        l(f"• Invertido:     {self.comp_inv} comp. | {self.inter_inv} interc. | {self.pas_inv} pasadas")
        l(f"• Teoría con n = {n}: mejor caso {n - 1} comp.; peor caso {n * (n - 1) // 2} comp.", "dim")

        h("6️⃣ INTERPRETACIÓN DE RESULTADOS")
        v_lider = self.ranking[0]
        if v_lider[0] == self.mas_vendido[0]:
            l(f"• {v_lider[0]} lidera en ingresos y además es el más vendido: precio y demanda se refuerzan.")
        else:
            l(f"• El liderazgo de ingresos no coincide con el más vendido: {v_lider[0]} lidera con "
              f"S/ {v_lider[3]:.2f} (precio S/ {v_lider[1]:.2f}), mientras {self.mas_vendido[0]} vende más "
              f"unidades ({self.mas_vendido[2]}). Un precio mayor puede generar más caja con menos porciones.")
        l(f"• {self.num_sobre_prom} de {n} platos superan el promedio (S/ {self.promedio:.2f}); "
          f"el resto aporta menos de lo esperado.")
        l(f"• La bandera detiene el algoritmo apenas una pasada no hace intercambios: ya ordenado necesita solo "
          f"{self.comp_ord} comparaciones y {self.inter_ord} intercambios, mientras que invertido exige "
          f"{self.comp_inv} comparaciones y {self.inter_inv} intercambios.")
        if self.d_u:
            l(f"• La búsqueda secuencial recorre desde el puesto #1; como el ranking está ordenado, el primer "
              f"plato bajo S/ {v_u:.2f} marca el 'corte': desde el puesto #{self.p_u} todos quedan por debajo.")
        else:
            l(f"• Todos los platos alcanzan S/ {v_u:.2f}: la búsqueda recorrió los {n} elementos sin hallar corte.")

        self.escribir(self.txt_reporte, v_R)
        self.reporte_plano = "".join(v_t for v_t, _ in v_R)

    # ------------------------------------------------------------------ paso a paso
    def actualizar_traza(self):
        v_R = [("Burbuja con bandera sobre los datos en el orden en que fueron ingresados.\n"
              "Se compara (ingreso, unidades) del par j y j+1; si el de la izquierda es MENOR, se intercambian.\n", "dim")]
        v_pasadas = {}
        for v_arr, v_j, v_cambio, v_pas in self.frames[1:]:
            v_pasadas.setdefault(v_pas, []).append((v_arr, v_j, v_cambio))

        for v_pas, v_eventos in v_pasadas.items():
            v_R.append((f"\nPASADA {v_pas}\n", "h"))
            v_hubo = False
            for v_arr, v_j, v_cambio in v_eventos:
                v_a, v_b = (v_arr[v_j + 1], v_arr[v_j]) if v_cambio else (v_arr[v_j], v_arr[v_j + 1])  # estado ANTES de comparar
                v_txt = (f"   j={v_j}: {v_a[0]} (S/{v_a[3]:.0f}, {v_a[2]}u)  vs  {v_b[0]} (S/{v_b[3]:.0f}, {v_b[2]}u)  → "
                       f"{'INTERCAMBIA' if v_cambio else 'no cambia'}\n")
                v_R.append((v_txt, "warn" if v_cambio else "n"))
                v_hubo = v_hubo or v_cambio
            if v_hubo:
                v_R.append(("   🚩 bandera = VERDADERA → continúa otra pasada\n", "info"))
            else:
                v_R.append(("   🏁 bandera = FALSA (sin intercambios) → el algoritmo se detiene\n", "ok"))
            v_R.append(("   Orden: " + " > ".join(v_p[0] for v_p in v_eventos[-1][0]) + "\n", "dim"))

        v_R.append((f"\nTOTAL: {self.comp} comparaciones | {self.inter} intercambios | {self.pas} pasadas\n", "h"))
        self.escribir(self.txt_traza, v_R)

    # ------------------------------------------------------------------ estadísticas
    def actualizar_estadisticas(self):
        n = len(self.ranking)
        v_ingresos = [v_p[3] for v_p in self.ranking]
        v_mediana = statistics.median(v_ingresos)
        v_desv = statistics.pstdev(v_ingresos) if n > 1 else 0.0
        v_cv = v_desv / self.promedio * 100 if self.promedio else 0
        v_precio_prom = sum(v_p[1] for v_p in self.ranking) / n
        v_ticket = self.ingreso_total / self.unidades_totales if self.unidades_totales else 0
        v_mayor, v_menor = self.ranking[0], self.ranking[-1]

        v_acum, v_k80 = 0.0, 0
        for v_p in self.ranking:
            v_acum += v_p[3]
            v_k80 += 1
            if self.ingreso_total and v_acum >= 0.8 * self.ingreso_total:
                break
        v_top3 = sum(v_p[3] for v_p in self.ranking[:3])
        v_pct3 = v_top3 / self.ingreso_total * 100 if self.ingreso_total else 0
        v_menos_vendido = min(self.ranking, key=lambda v_x: v_x[2])

        v_R = [("📈 ESTADÍSTICAS DEL MENÚ\n", "h"),
             (f"\n• Platos en el ranking: {n}\n"
              f"• Mayor ingreso: {v_mayor[0]} (S/ {v_mayor[3]:.2f})\n"
              f"• Menor ingreso: {v_menor[0]} (S/ {v_menor[3]:.2f})\n"
              f"• Rango de ingresos: S/ {v_mayor[3] - v_menor[3]:.2f}\n"
              f"• Mediana de ingresos: S/ {v_mediana:.2f}\n"
              f"• Desviación estándar: S/ {v_desv:.2f}  (coef. de variación {v_cv:.1f}%)\n", "n"),
             ("\n💰 PRECIOS Y VENTAS\n", "h"),
             (f"\n• Precio promedio (simple): S/ {v_precio_prom:.2f}\n"
              f"• Precio promedio ponderado por unidad vendida: S/ {v_ticket:.2f}\n"
              f"• Unidades promedio por plato: {self.unidades_totales / n:.1f}\n"
              f"• Menos vendido: {v_menos_vendido[0]} ({v_menos_vendido[2]} u)\n", "n"),
             ("\n🎯 CONCENTRACIÓN (Pareto)\n", "h"),
             (f"\n• El Top 3 aporta el {v_pct3:.1f}% del ingreso total.\n"
              f"• Se necesitan {v_k80} de {n} platos para alcanzar el 80% del ingreso.\n", "n"),
             (f"\n• Platos bajo el umbral (S/ {self.umbral_actual:.2f}): {len(self.lista_u)} de {n}\n", "info")]
        self.escribir(self.txt_stats, v_R)

    # ------------------------------------------------------------------ gráfico
    def dibujar_grafico(self):
        v_c = self.canvas
        v_c.delete("all")
        self.barras = []
        v_w, h = v_c.winfo_width(), v_c.winfo_height()
        v_data = self.anim_data if self.anim_data is not None else self.ranking
        if v_w < 150 or h < 110 or not v_data:
            return

        v_idx = 3 if self.var_metrica.get() == "ingreso" else 2
        v_simb = "S/" if v_idx == 3 else ""
        v_vals = [v_p[v_idx] for v_p in v_data]
        v_prom = sum(v_vals) / len(v_vals)
        v_u = self.umbral_actual
        v_max_val = max(max(v_vals), v_prom, v_u if v_idx == 3 else 0, 1.0)

        v_ml, v_mr, v_ms, v_mi = 52, 20, 26, 46
        v_aw = max(v_w - v_ml - v_mr, 60)
        v_ah = max(h - v_ms - v_mi, 40)
        v_y_base = v_ms + v_ah

        # Cuadrícula y eje Y
        for v_k in range(5):
            v_v = v_max_val * v_k / 4
            v_y = v_y_base - (v_v / v_max_val) * v_ah
            v_c.create_line(v_ml, v_y, v_w - v_mr, v_y, fill="#2E2766")
            v_c.create_text(v_ml - 6, v_y, text=f"{v_v:.0f}", anchor="e", fill="#8B8FC7", font=("Segoe UI", 8))

        v_titulo = "Ingreso por plato (S/)" if v_idx == 3 else "Unidades vendidas"
        if self.animando:
            v_titulo += "  •  ANIMACIÓN (orden de ingreso → ordenado)"
        v_c.create_text(v_ml, 10, text=v_titulo, anchor="w", fill=self.c_lavanda, font=("Segoe UI", 8.5, "bold"))

        # Línea de promedio
        v_y_prom = v_y_base - (v_prom / v_max_val) * v_ah
        v_c.create_line(v_ml - 5, v_y_prom, v_w - v_mr, v_y_prom, fill="#F472B6", dash=(5, 4), width=1.8)
        v_c.create_text(v_w - v_mr - 4, v_y_prom - 9, text=f"Prom: {v_simb}{v_prom:.0f}", anchor="e",
                      fill="#F9A8D4", font=("Segoe UI", 8, "bold"))

        # Línea de umbral (solo ingreso)
        if v_idx == 3:
            v_y_u = v_y_base - (v_u / v_max_val) * v_ah
            v_c.create_line(v_ml - 5, v_y_u, v_w - v_mr, v_y_u, fill="#7DD3FC", dash=(2, 3), width=1.5)
            v_c.create_text(v_ml + 4, v_y_u - 9, text=f"Umbral: S/{v_u:.0f}", anchor="w",
                          fill="#7DD3FC", font=("Segoe UI", 8, "bold"))

        n = len(v_data)
        v_hueco = v_aw / n
        v_ancho = max(min(v_hueco * 0.62, 68), 16)
        for v_i, v_p in enumerate(v_data):
            v_cx = v_ml + v_i * v_hueco + v_hueco / 2
            v_x0, v_x1 = v_cx - v_ancho / 2, v_cx + v_ancho / 2
            v_alto = (v_p[v_idx] / v_max_val) * v_ah
            v_y0 = v_y_base - v_alto

            if self.animando and self.anim_hl and self.anim_hl[0] is not None and v_i in (self.anim_hl[0], self.anim_hl[0] + 1):
                v_fill_c, v_out_c = ("#F472B6", "#FDF2F8") if self.anim_hl[1] else ("#38BDF8", "#E0F2FE")
            elif not self.animando and (v_i + 1) in self.resaltados:
                v_fill_c, v_out_c = "#A855F7", "#FEF08A"
            elif v_idx == 3 and v_p[3] < v_u:
                v_fill_c, v_out_c = "#7C3AED", "#DDD6FE"
            else:
                v_fill_c, v_out_c = "#3B82F6", "#BFDBFE"

            v_c.create_rectangle(v_x0, v_y0, v_x1, v_y_base, fill=v_fill_c, outline=v_out_c, width=1.5)
            v_c.create_text(v_cx, v_y0 - 10, text=f"{v_simb}{v_p[v_idx]:.0f}", fill="white", font=("Segoe UI", 8.5, "bold"))
            v_etiqueta = v_p[0] if len(v_p[0]) <= 10 else v_p[0][:9] + "…"
            v_c.create_text(v_cx, v_y_base + 13, text=v_etiqueta, fill=self.c_lavanda, font=("Segoe UI", 8.5))
            if not self.animando:
                v_med = {0: "🥇", 1: "🥈", 2: "🥉"}.get(v_i, f"#{v_i + 1}")
                v_c.create_text(v_cx, v_y_base + 30, text=v_med, fill="#FDE68A", font=("Segoe UI", 9))
            self.barras.append((v_x0, v_x1, v_i))

    def click_grafico(self, v_event):
        if self.animando or self.anim_data is not None:
            return
        for v_x0, v_x1, v_i in self.barras:
            if v_x0 <= v_event.x <= v_x1:
                v_p = self.ranking[v_i]
                self.resaltados = {v_i + 1}
                self.actualizar_tabla()
                self.dibujar_grafico()
                self.status(f"⭐ #{v_i + 1} {v_p[0]} — S/ {v_p[3]:.2f} ({v_p[2]} unidades)")
                return

    # ------------------------------------------------------------------ animación
    def toggle_animacion(self):
        if self.animando:
            self.detener_animacion()
            return
        if len(self.frames) < 2:
            self.status("ℹ️ Se necesitan al menos 2 platos para animar.")
            return
        self.resaltados = set()
        self.actualizar_tabla()
        self.animando = True
        self.anim_i = 0
        self.btn_anim.config(text="⏹ Detener animación")
        self.nb.select(self.tab_traza)
        self.paso_animacion()

    def paso_animacion(self):
        if not self.animando:
            return
        if self.anim_i >= len(self.frames):
            self.detener_animacion()
            self.status("🎉 Animación completada: el ranking quedó ordenado.")
            return
        v_arr, v_j, v_cambio, v_pas = self.frames[self.anim_i]
        self.anim_data = v_arr
        self.anim_hl = (v_j, v_cambio)
        self.dibujar_grafico()
        if v_j is None:
            self.status("▶ Datos en el orden original (sin ordenar)…")
        else:
            v_a, v_b = v_arr[v_j], v_arr[v_j + 1]
            self.status(f"🫧 Pasada {v_pas}, j={v_j}: comparando {v_arr[v_j][0]} y {v_arr[v_j + 1][0]} → "
                        f"{'INTERCAMBIO' if v_cambio else 'sin cambio'}")
        self.anim_i += 1
        self.anim_job = self.root.after(self.var_vel.get(), self.paso_animacion)

    def detener_animacion(self, silencioso=False):
        if self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None
        v_was = self.animando
        self.animando = False
        self.anim_data = None
        self.anim_hl = None
        self.btn_anim.config(text="▶ Animar burbuja")
        if v_was and not silencioso:
            self.dibujar_grafico()
            self.status("⏹ Animación detenida.")

    # ------------------------------------------------------------------ búsquedas interactivas
    def buscar_plato_interactivo(self):
        v_nombre = self.ent_buscar.get().strip()
        if not v_nombre:
            messagebox.showinfo("Búsqueda", "Escribe un nombre de plato para buscar.")
            return
        v_puesto, v_plato, v_pasos = busqueda_secuencial_nombre(self.ranking, v_nombre)
        if v_puesto is not None:
            self.resaltados = {v_puesto}
            self.lbl_busqueda_vivo.config(
                text=f"✅ '{v_plato[0]}' está en el Puesto #{v_puesto} (Ingreso: S/ {v_plato[3]:.2f}, {v_pasos} pasos).")
        else:
            self.resaltados = set()
            v_sugeridos = difflib.get_close_matches(v_nombre, [v_p[0] for v_p in self.ranking], n=2, cutoff=0.5)
            v_extra = f" ¿Quisiste decir: {' o '.join(v_sugeridos)}?" if v_sugeridos else ""
            self.lbl_busqueda_vivo.config(
                text=f"❌ '{v_nombre}' no existe en el ranking ({v_pasos} pasos secuenciales).{v_extra}")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if v_puesto is not None and self.tree.exists(str(v_puesto)):
            self.tree.see(str(v_puesto))

    def buscar_menor_umbral_interactivo(self):
        self.aplicar_umbral_silencioso()
        v_u = self.umbral_actual
        v_puesto, v_plato, v_pasos = busqueda_secuencial_primer_menor_umbral(self.ranking, v_u)
        if v_puesto is not None:
            self.resaltados = {v_puesto}
            self.lbl_busqueda_vivo.config(
                text=f"🎯 1° < S/{v_u:.0f}: Puesto #{v_puesto} — {v_plato[0]} (S/ {v_plato[3]:.2f}, en {v_pasos} pasos).")
        else:
            self.resaltados = set()
            self.lbl_busqueda_vivo.config(text=f"ℹ️ Todos los platos tienen ingreso ≥ S/ {v_u:.2f} ({v_pasos} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if v_puesto is not None and self.tree.exists(str(v_puesto)):
            self.tree.see(str(v_puesto))

    def buscar_todos_menor_umbral(self):
        self.aplicar_umbral_silencioso()
        v_u = self.umbral_actual
        v_lista, v_pasos = busqueda_secuencial_todos_menor_umbral(self.ranking, v_u)
        self.resaltados = {v_pu for v_pu, _ in v_lista}
        if v_lista:
            v_nombres = ", ".join(f"#{v_pu} {v_p[0]}" for v_pu, v_p in v_lista)
            self.lbl_busqueda_vivo.config(text=f"📉 {len(v_lista)} plato(s) < S/{v_u:.0f} ({v_pasos} pasos): {v_nombres}")
        else:
            self.lbl_busqueda_vivo.config(text=f"✅ Ningún plato está por debajo de S/ {v_u:.2f} ({v_pasos} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()

    def aplicar_umbral_silencioso(self):
        """Si el usuario cambió el umbral sin pulsar 'Aplicar', lo toma antes de buscar."""
        try:
            v_u = float(self.var_umbral.get().replace(",", "."))
            if v_u >= 0 and v_u != self.umbral_actual:
                self.umbral_actual = v_u
                self.recalcular_todo()
        except ValueError:
            self.var_umbral.set(f"{self.umbral_actual:g}")


if __name__ == "__main__":
    v_root = tk.Tk()
    v_app = AppRankingPlatosDinamico(v_root)
    v_root.mainloop()
