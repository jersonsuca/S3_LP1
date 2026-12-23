"""
Visualizador de algoritmos de ordenamiento (tkinter)
- Seleccion, Burbuja, Insercion, Insercion con incremento (Shell) y Quick Sort
- Barras animadas + prueba de escritorio en tabla
- Panel con el codigo C++ del metodo: la linea que se ejecuta se ilumina
- Tonos morados y azules
"""
import random
import re
import tkinter as tk
from tkinter import ttk, messagebox

# ----------------------------------------------------------------------
# Paleta (morados y azules)
# ----------------------------------------------------------------------
K_BG = "#120e2b"          # fondo general
K_PANEL = "#1d1744"       # paneles
K_PANEL2 = "#2a2060"      # paneles claros
K_TXT = "#e8e0ff"         # texto
K_MUTED = "#a99ee0"       # texto secundario
K_BTN_PURPLE = "#7b2cbf"
K_BTN_PURPLE_H = "#9d4edd"
K_BTN_BLUE = "#3a5ce5"
K_BTN_BLUE_H = "#5b7bff"

K_COLORES = {
    "normal": "#4361ee",   # azul
    "cmp": "#a06cd5",      # morado (se compara)
    "swap": "#d8b4fe",     # lila (se mueve / intercambia)
    "pivot": "#5a189a",    # morado oscuro (pivote / menor actual)
    "key": "#90e0ef",      # celeste (clave / posicion actual)
    "sorted": "#48bfe3",   # azul claro (ya ordenado)
}
K_LEYENDA = [
    ("normal", "Sin procesar"),
    ("cmp", "Comparando"),
    ("swap", "Intercambio / desplazo"),
    ("pivot", "Pivote / menor"),
    ("key", "Clave / posicion"),
    ("sorted", "Ordenado"),
]


# ----------------------------------------------------------------------
# Codigo C++ que se muestra en el panel (la linea resaltada sigue la ejecucion)
# ----------------------------------------------------------------------
K_CODIGO = {
    "Seleccion": """void seleccion(int d[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int menor = i;
        for (int j = i + 1; j < n; j++) {
            if (d[j] < d[menor])
                menor = j;
        }
        if (menor != i)
            swap(d[i], d[menor]);
    }
}""",
    "Burbuja": """void burbuja(int d[], int n) {
    for (int p = 1; p < n; p++) {
        bool hubo = false;
        for (int j = 0; j < n - p; j++) {
            if (d[j] > d[j + 1]) {
                swap(d[j], d[j + 1]);
                hubo = true;
            }
        }
        if (!hubo) break;
    }
}""",
    "Insercion": """void insercion(int d[], int n) {
    for (int i = 1; i < n; i++) {
        int clave = d[i];
        int j = i - 1;
        while (j >= 0 && d[j] > clave) {
            d[j + 1] = d[j];
            j--;
        }
        d[j + 1] = clave;
    }
}""",
    "Insercion con incremento": """void shell(int d[], int n) {
    for (int inc = n / 2; inc > 0; inc /= 2) {
        for (int i = inc; i < n; i++) {
            int clave = d[i];
            int j = i;
            while (j >= inc && d[j - inc] > clave) {
                d[j] = d[j - inc];
                j -= inc;
            }
            d[j] = clave;
        }
    }
}""",
    "Quick Sort": """void quickSort(int d[], int ini, int fin) {
    if (ini < fin) {
        int p = particion(d, ini, fin);
        quickSort(d, ini, p - 1);
        quickSort(d, p + 1, fin);
    }
}

int particion(int d[], int ini, int fin) {
    int pivote = d[fin];
    int i = ini - 1;
    for (int j = ini; j < fin; j++) {
        if (d[j] <= pivote) {
            i++;
            swap(d[i], d[j]);
        }
    }
    swap(d[i + 1], d[fin]);
    return i + 1;
}""",
}
K_CODIGO = {v_k: v_v.split("\n") for v_k, v_v in K_CODIGO.items()}


# ----------------------------------------------------------------------
# Algoritmos como generadores.
# Cada paso hace: yield (copia_del_arreglo, marcas, fila_de_tabla, linea_cpp)
#   marcas: {indice: rol}   fila: (referencia, comparacion, accion) o None
#   linea_cpp: indice (desde 0) de la linea de CODIGO que se esta ejecutando
# ----------------------------------------------------------------------
def mk(v_done, *v_pares):
    v_m = {v_k: "sorted" for v_k in v_done}
    for v_idx, v_rol in v_pares:
        v_m[v_idx] = v_rol
    return v_m


def seleccion(v_a):
    v_n = len(v_a)
    yield list(v_a), {}, None, 0
    v_done = set()
    for v_i in range(v_n - 1):
        v_ref = f"Pasada {v_i + 1}"
        v_m = v_i
        yield list(v_a), mk(v_done, (v_i, "key")), None, 1
        yield list(v_a), mk(v_done, (v_i, "key")), None, 2
        yield list(v_a), mk(v_done, (v_i, "key")), None, 3
        for v_j in range(v_i + 1, v_n):
            v_si = v_a[v_j] < v_a[v_m]
            yield (list(v_a), mk(v_done, (v_i, "key"), (v_m, "pivot"), (v_j, "cmp")),
                   (v_ref, f"{v_a[v_j]} < {v_a[v_m]}", f"Si: menor en pos {v_j}" if v_si else "No"), 4)
            if v_si:
                v_m = v_j
                yield list(v_a), mk(v_done, (v_i, "key"), (v_m, "pivot")), None, 5
        if v_m != v_i:
            yield list(v_a), mk(v_done, (v_i, "key"), (v_m, "pivot")), None, 7
            v_a[v_i], v_a[v_m] = v_a[v_m], v_a[v_i]
            yield (list(v_a), mk(v_done, (v_i, "swap"), (v_m, "swap")),
                   (v_ref, "-", f"Intercambio [{v_i}] <-> [{v_m}]"), 8)
        else:
            yield list(v_a), mk(v_done, (v_i, "key")), (v_ref, "-", "Sin intercambio"), 7
        v_done.add(v_i)


def burbuja(v_a):
    v_n = len(v_a)
    yield list(v_a), {}, None, 0
    v_done = set()
    for v_p in range(1, v_n):
        v_ref = f"Pasada {v_p}"
        v_hubo = False
        yield list(v_a), mk(v_done), None, 1
        yield list(v_a), mk(v_done), None, 2
        yield list(v_a), mk(v_done), None, 3
        for v_j in range(v_n - v_p):
            v_c = f"{v_a[v_j]} > {v_a[v_j + 1]}"
            if v_a[v_j] > v_a[v_j + 1]:
                yield list(v_a), mk(v_done, (v_j, "cmp"), (v_j + 1, "cmp")), None, 4
                v_a[v_j], v_a[v_j + 1] = v_a[v_j + 1], v_a[v_j]
                yield (list(v_a), mk(v_done, (v_j, "swap"), (v_j + 1, "swap")),
                       (v_ref, v_c, f"Si: intercambio [{v_j}] <-> [{v_j + 1}]"), 5)
                v_hubo = True
                yield list(v_a), mk(v_done, (v_j, "swap"), (v_j + 1, "swap")), None, 6
            else:
                yield (list(v_a), mk(v_done, (v_j, "cmp"), (v_j + 1, "cmp")),
                       (v_ref, v_c, "No cambia"), 4)
        v_done.add(v_n - v_p)
        yield list(v_a), mk(v_done), None, 9
        if not v_hubo:
            break


def insercion(v_a):
    v_n = len(v_a)
    yield list(v_a), {}, None, 0
    v_done = {0}
    for v_i in range(1, v_n):
        v_ref = f"Pasada {v_i}"
        v_clave = v_a[v_i]
        v_j = v_i - 1
        yield list(v_a), mk(v_done, (v_i, "key")), None, 1
        yield (list(v_a), mk(v_done, (v_i, "key")),
               (v_ref, f"clave = {v_clave}", "Tomo la clave"), 2)
        yield list(v_a), mk(v_done, (v_i, "key")), None, 3
        v_cortado = False
        while v_j >= 0:
            v_c = f"{v_a[v_j]} > {v_clave}"
            if v_a[v_j] > v_clave:
                yield list(v_a), mk(v_done, (v_j, "cmp"), (v_j + 1, "key")), None, 4
                v_a[v_j + 1] = v_a[v_j]
                yield (list(v_a), mk(v_done, (v_j + 1, "swap"), (v_j, "cmp")),
                       (v_ref, v_c, f"Si: desplazo a pos {v_j + 1}"), 5)
                yield list(v_a), mk(v_done, (v_j + 1, "swap"), (v_j, "cmp")), None, 6
                v_j -= 1
            else:
                yield (list(v_a), mk(v_done, (v_j, "cmp"), (v_j + 1, "key")),
                       (v_ref, v_c, "No: se detiene"), 4)
                v_cortado = True
                break
        if not v_cortado:
            yield list(v_a), mk(v_done, (v_j + 1, "key")), None, 4
        v_a[v_j + 1] = v_clave
        yield (list(v_a), mk(v_done, (v_j + 1, "key")),
               (v_ref, "-", f"Inserta {v_clave} en pos {v_j + 1}"), 8)
        v_done = set(range(v_i + 1))


def shell(v_a):
    v_n = len(v_a)
    yield list(v_a), {}, None, 0
    v_inc = v_n // 2
    v_ronda = 0
    while v_inc > 0:
        v_ronda += 1
        v_ref = f"Ronda {v_ronda} (inc={v_inc})"
        yield list(v_a), mk(set()), None, 1
        for v_i in range(v_inc, v_n):
            v_clave = v_a[v_i]
            v_j = v_i
            yield list(v_a), mk(set(), (v_i, "key")), None, 2
            yield (list(v_a), mk(set(), (v_i, "key")),
                   (v_ref, f"clave = {v_clave}", f"Tomo la clave de pos {v_i}"), 3)
            yield list(v_a), mk(set(), (v_i, "key")), None, 4
            v_cortado = False
            while v_j >= v_inc:
                v_c = f"{v_a[v_j - v_inc]} > {v_clave}"
                if v_a[v_j - v_inc] > v_clave:
                    yield list(v_a), mk(set(), (v_j - v_inc, "cmp"), (v_j, "key")), None, 5
                    v_a[v_j] = v_a[v_j - v_inc]
                    yield (list(v_a), mk(set(), (v_j, "swap"), (v_j - v_inc, "cmp")),
                           (v_ref, v_c, f"Si: desplazo a pos {v_j}"), 6)
                    yield list(v_a), mk(set(), (v_j, "swap"), (v_j - v_inc, "cmp")), None, 7
                    v_j -= v_inc
                else:
                    yield (list(v_a), mk(set(), (v_j - v_inc, "cmp"), (v_j, "key")),
                           (v_ref, v_c, "No: se detiene"), 5)
                    v_cortado = True
                    break
            if not v_cortado:
                yield list(v_a), mk(set(), (v_j, "key")), None, 5
            v_a[v_j] = v_clave
            yield (list(v_a), mk(set(), (v_j, "key")),
                   (v_ref, "-", f"Inserta {v_clave} en pos {v_j}"), 9)
        v_inc //= 2


def _particion(v_a, v_lo, v_hi, v_done, v_st):
    v_st["n"] += 1
    v_ref = f"Particion {v_st['n']} [{v_lo}..{v_hi}]"
    v_pivote = v_a[v_hi]
    v_i = v_lo - 1
    yield list(v_a), mk(v_done, (v_hi, "pivot")), None, 8
    yield (list(v_a), mk(v_done, (v_hi, "pivot")),
           (v_ref, f"pivote = {v_pivote}", f"i = {v_i}"), 9)
    yield list(v_a), mk(v_done, (v_hi, "pivot")), None, 10
    yield list(v_a), mk(v_done, (v_hi, "pivot")), None, 11
    for v_j in range(v_lo, v_hi):
        v_c = f"{v_a[v_j]} <= {v_pivote}"
        if v_a[v_j] <= v_pivote:
            yield list(v_a), mk(v_done, (v_hi, "pivot"), (v_j, "cmp")), None, 12
            v_i += 1
            yield list(v_a), mk(v_done, (v_hi, "pivot"), (v_i, "key"), (v_j, "cmp")), None, 13
            v_a[v_i], v_a[v_j] = v_a[v_j], v_a[v_i]
            yield (list(v_a), mk(v_done, (v_hi, "pivot"), (v_i, "swap"), (v_j, "swap")),
                   (v_ref, v_c, f"Si: i={v_i}, intercambio [{v_i}] <-> [{v_j}]"), 14)
        else:
            yield (list(v_a), mk(v_done, (v_hi, "pivot"), (v_j, "cmp")), (v_ref, v_c, "No"), 12)
    v_p = v_i + 1
    v_a[v_p], v_a[v_hi] = v_a[v_hi], v_a[v_p]
    v_done.add(v_p)
    yield (list(v_a), mk(v_done, (v_p, "pivot")),
           (v_ref, f"P = i+1 = {v_i}+1 = {v_p}", f"Intercambio [{v_p}] <-> [{v_hi}]"), 17)
    yield list(v_a), mk(v_done, (v_p, "pivot")), None, 18
    return v_p


def _qs(v_a, v_lo, v_hi, v_done, v_st):
    if v_lo < v_hi:
        yield list(v_a), mk(v_done), None, 1
        yield list(v_a), mk(v_done), None, 2
        v_p = yield from _particion(v_a, v_lo, v_hi, v_done, v_st)
        yield list(v_a), mk(v_done), None, 3
        yield from _qs(v_a, v_lo, v_p - 1, v_done, v_st)
        yield list(v_a), mk(v_done), None, 4
        yield from _qs(v_a, v_p + 1, v_hi, v_done, v_st)
    elif v_lo == v_hi:
        v_done.add(v_lo)


def quick(v_a):
    yield list(v_a), mk(set()), None, 0
    yield from _qs(v_a, 0, len(v_a) - 1, set(), {"n": 0})


K_ALGORITMOS = {
    "Seleccion": seleccion,
    "Burbuja": burbuja,
    "Insercion": insercion,
    "Insercion con incremento": shell,
    "Quick Sort": quick,
}


# ----------------------------------------------------------------------
# Interfaz grafica
# ----------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Visualizador de ordenamientos")
        self.geometry("1420x800")
        self.minsize(1100, 680)
        self.configure(bg=K_BG)

        self.original = [64, 25, 12, 22, 11]
        self.estado = (list(self.original), {})
        self.gen = None
        self.algo = None
        self.corriendo = False
        self.after_id = None
        self.pasos = 0
        self.botones_algo = {}

        self._estilos()
        self._construir()
        self.mostrar_codigo(None)
        self.dibujar(*self.estado)

    # ---------- construccion ----------
    def _estilos(self):
        v_st = ttk.Style(self)
        v_st.theme_use("clam")
        v_st.configure("Treeview", background=K_PANEL, fieldbackground=K_PANEL,
                     foreground=K_TXT, rowheight=24, borderwidth=0,
                     font=("Consolas", 10))
        v_st.configure("Treeview.Heading", background=K_BTN_PURPLE, foreground="white",
                     font=("Segoe UI", 10, "bold"), relief="flat")
        v_st.map("Treeview", background=[("selected", K_BTN_BLUE)])
        v_st.map("Treeview.Heading", background=[("active", K_BTN_PURPLE_H)])
        v_st.configure("Vertical.TScrollbar", background=K_PANEL2, troughcolor=K_PANEL,
                     bordercolor=K_PANEL, arrowcolor=K_TXT)

    def _boton(self, v_padre, v_texto, v_comando, v_color, v_hover, v_ancho=None):
        v_b = tk.Button(v_padre, text=v_texto, command=v_comando, bg=v_color, fg="white",
                      activebackground=v_hover, activeforeground="white",
                      relief="flat", bd=0, cursor="hand2", padx=12, pady=7,
                      font=("Segoe UI", 10, "bold"), width=v_ancho)
        v_b.bind("<Enter>", lambda v_e: v_b.config(bg=v_hover) if v_b["state"] != "disabled" else None)
        v_b.bind("<Leave>", lambda v_e: v_b.config(bg=v_b._color))
        v_b._color = v_color
        v_b._hover = v_hover
        return v_b

    def _construir(self):
        # Titulo
        tk.Label(self, text="Visualizador de algoritmos de ordenamiento",
                 bg=K_BG, fg=K_TXT, font=("Segoe UI", 18, "bold")).pack(pady=(12, 2))
        tk.Label(self, text="Elige un metodo y mira como se ordenan las barras y que linea de C++ se ejecuta",
                 bg=K_BG, fg=K_MUTED, font=("Segoe UI", 10)).pack()

        # Entrada de valores
        v_f1 = tk.Frame(self, bg=K_PANEL)
        v_f1.pack(fill="x", padx=14, pady=(10, 4))
        tk.Label(v_f1, text="Valores (separados por coma o espacio):", bg=K_PANEL,
                 fg=K_TXT, font=("Segoe UI", 10)).pack(side="left", padx=(10, 6), pady=10)
        self.entrada = tk.Entry(v_f1, width=34, bg=K_PANEL2, fg="white",
                                insertbackground="white", relief="flat",
                                font=("Consolas", 11))
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.entrada.pack(side="left", padx=4, ipady=4)
        self.entrada.bind("<Return>", lambda v_e: self.cargar())
        self._boton(v_f1, "Cargar valores", self.cargar, K_BTN_BLUE, K_BTN_BLUE_H).pack(side="left", padx=6)
        self._boton(v_f1, "Aleatorio", self.aleatorio, K_BTN_PURPLE, K_BTN_PURPLE_H).pack(side="left", padx=2)

        # Botones de algoritmos
        v_f2 = tk.Frame(self, bg=K_BG)
        v_f2.pack(fill="x", padx=14, pady=4)
        for v_k, v_nombre in enumerate(K_ALGORITMOS):
            v_color, v_hover = (K_BTN_PURPLE, K_BTN_PURPLE_H) if v_k % 2 == 0 else (K_BTN_BLUE, K_BTN_BLUE_H)
            v_b = self._boton(v_f2, v_nombre, lambda v_n=v_nombre: self.iniciar(v_n), v_color, v_hover)
            v_b.pack(side="left", expand=True, fill="x", padx=3)
            self.botones_algo[v_nombre] = v_b

        # Controles
        v_f3 = tk.Frame(self, bg=K_BG)
        v_f3.pack(fill="x", padx=14, pady=4)
        self.b_pausa = self._boton(v_f3, "Pausar", self.pausar, K_PANEL2, K_BTN_PURPLE)
        self.b_pausa.pack(side="left", padx=3)
        self.b_paso = self._boton(v_f3, "Paso a paso", self.un_paso, K_PANEL2, K_BTN_BLUE)
        self.b_paso.pack(side="left", padx=3)
        self._boton(v_f3, "Reiniciar", self.reiniciar, K_PANEL2, K_BTN_PURPLE).pack(side="left", padx=3)
        tk.Label(v_f3, text="Velocidad:", bg=K_BG, fg=K_TXT,
                 font=("Segoe UI", 10)).pack(side="left", padx=(24, 4))
        self.vel = tk.Scale(v_f3, from_=1, to=100, orient="horizontal", length=200,
                            bg=K_BG, fg=K_TXT, troughcolor=K_PANEL2, highlightthickness=0,
                            activebackground=K_BTN_PURPLE_H, bd=0)
        self.vel.set(60)
        self.vel.pack(side="left")
        self.lbl_estado = tk.Label(v_f3, text="Listo", bg=K_BG, fg=K_MUTED,
                                   font=("Segoe UI", 10, "italic"))
        self.lbl_estado.pack(side="right", padx=8)

        # Cuerpo: izquierda (barras + tabla) y derecha (codigo C++)
        v_cuerpo = tk.Frame(self, bg=K_BG)
        v_cuerpo.pack(fill="both", expand=True, padx=14, pady=(2, 12))

        v_der = tk.Frame(v_cuerpo, bg=K_PANEL)
        v_der.pack(side="right", fill="y", padx=(10, 0))
        v_izq = tk.Frame(v_cuerpo, bg=K_BG)
        v_izq.pack(side="left", fill="both", expand=True)

        # --- izquierda: canvas, leyenda, tabla
        self.canvas = tk.Canvas(v_izq, bg=K_PANEL, height=300, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, pady=(4, 2))
        self.canvas.bind("<Configure>", lambda v_e: self.dibujar(*self.estado))

        v_f4 = tk.Frame(v_izq, bg=K_BG)
        v_f4.pack(fill="x")
        for v_clave, v_texto in K_LEYENDA:
            tk.Label(v_f4, bg=K_COLORES[v_clave], width=2).pack(side="left", padx=(8, 3), pady=4)
            tk.Label(v_f4, text=v_texto, bg=K_BG, fg=K_MUTED,
                     font=("Segoe UI", 9)).pack(side="left")

        v_f5 = tk.Frame(v_izq, bg=K_BG)
        v_f5.pack(fill="both", expand=True, pady=(4, 0))
        tk.Label(v_f5, text="Prueba de escritorio", bg=K_BG, fg=K_TXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        v_cols = ("paso", "ref", "comp", "accion", "arreglo")
        self.tabla = ttk.Treeview(v_f5, columns=v_cols, show="headings", height=7)
        for v_c, v_t, v_w in zip(v_cols, ("Paso", "Referencia", "Comparacion", "Accion", "Arreglo"),
                           (45, 170, 120, 220, 300)):
            self.tabla.heading(v_c, text=v_t)
            self.tabla.column(v_c, width=v_w, anchor="w")
        self.tabla.tag_configure("par", background=K_PANEL)
        self.tabla.tag_configure("impar", background="#241c52")
        self.tabla.tag_configure("mov", foreground="#d8b4fe")
        v_sb = ttk.Scrollbar(v_f5, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=v_sb.set)
        v_sb.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- derecha: codigo C++
        v_cab = tk.Frame(v_der, bg=K_PANEL)
        v_cab.pack(fill="x", padx=8, pady=(8, 4))
        self.lbl_codigo = tk.Label(v_cab, text="Codigo C++", bg=K_PANEL, fg=K_TXT,
                                   font=("Segoe UI", 11, "bold"))
        self.lbl_codigo.pack(side="left")
        self._boton(v_cab, "Copiar", self.copiar_codigo, K_BTN_BLUE, K_BTN_BLUE_H).pack(side="right")

        v_marco = tk.Frame(v_der, bg=K_PANEL)
        v_marco.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.codigo = tk.Text(v_marco, width=54, bg="#17123a", fg=K_TXT, relief="flat",
                              font=("Consolas", 11), wrap="none", cursor="arrow",
                              padx=6, pady=6, spacing1=2, spacing3=2,
                              selectbackground=K_BTN_BLUE, highlightthickness=0)
        v_sy = ttk.Scrollbar(v_marco, orient="vertical", command=self.codigo.yview)
        v_sx = ttk.Scrollbar(v_marco, orient="horizontal", command=self.codigo.xview)
        self.codigo.configure(yscrollcommand=v_sy.set, xscrollcommand=v_sx.set)
        v_sy.pack(side="right", fill="y")
        v_sx.pack(side="bottom", fill="x")
        self.codigo.pack(side="left", fill="both", expand=True)
        # etiquetas de color (la ultima creada tiene mayor prioridad)
        self.codigo.tag_configure("num", foreground="#6f64b5")
        self.codigo.tag_configure("kw", foreground="#9d8cff")
        self.codigo.tag_configure("tipo", foreground="#4cc9f0")
        self.codigo.tag_configure("lit", foreground="#d8b4fe")
        self.codigo.tag_configure("actual", background="#6d4aff", foreground="#ffffff")

    # ---------- panel de codigo ----------
    def mostrar_codigo(self, v_nombre):
        v_t = self.codigo
        v_t.config(state="normal")
        v_t.delete("1.0", "end")
        if v_nombre is None:
            self.lbl_codigo.config(text="Codigo C++")
            v_t.insert("1.0", "\n  Elige un metodo para ver\n  su codigo en C++ aqui.\n\n"
                            "  La linea que se esta\n  ejecutando se ilumina.")
            v_t.tag_add("lit", "1.0", "end")
            v_t.config(state="disabled")
            return
        self.lbl_codigo.config(text=f"Codigo C++ - {v_nombre}")
        v_lineas = K_CODIGO[v_nombre]
        for v_k, v_linea in enumerate(v_lineas, start=1):
            v_t.insert("end", f"{v_k:>2}  {v_linea}\n")
        # colores de sintaxis
        for v_k, v_linea in enumerate(v_lineas, start=1):
            v_t.tag_add("num", f"{v_k}.0", f"{v_k}.2")
            for v_patron, v_tag in ((r"\b(for|while|if|else|return|break)\b", "kw"),
                                (r"\b(void|int|bool)\b", "tipo"),
                                (r"\b(true|false)\b|\b\d+\b", "lit")):
                for v_m in re.finditer(v_patron, v_linea):
                    v_t.tag_add(v_tag, f"{v_k}.{v_m.start() + 4}", f"{v_k}.{v_m.end() + 4}")
        v_t.config(state="disabled")

    def resaltar(self, v_linea):
        v_t = self.codigo
        v_t.tag_remove("actual", "1.0", "end")
        if v_linea is None:
            return
        v_n = v_linea + 1
        v_t.tag_add("actual", f"{v_n}.0", f"{v_n}.end+1c")
        v_t.see(f"{v_n}.0")

    def copiar_codigo(self):
        if self.algo is None:
            messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
            return
        self.clipboard_clear()
        self.clipboard_append("\n".join(K_CODIGO[self.algo]))
        self.lbl_estado.config(text="Codigo C++ copiado al portapapeles")

    # ---------- datos ----------
    def _leer_valores(self):
        v_txt = self.entrada.get().replace(",", " ").split()
        try:
            v_vals = [int(v_x) for v_x in v_txt]
        except ValueError:
            messagebox.showerror("Valores no validos", "Escribe solo numeros enteros.")
            return None
        if not 2 <= len(v_vals) <= 30:
            messagebox.showerror("Cantidad no valida", "Ingresa entre 2 y 30 valores.")
            return None
        return v_vals

    def cargar(self):
        v_vals = self._leer_valores()
        if v_vals is None:
            return
        self.original = v_vals
        self.reiniciar()

    def aleatorio(self):
        v_n = random.randint(8, 15)
        self.original = random.sample(range(5, 100), v_n)
        self.entrada.delete(0, "end")
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.reiniciar()

    # ---------- dibujo ----------
    def dibujar(self, v_arr, v_marcas):
        self.estado = (v_arr, v_marcas)
        v_c = self.canvas
        v_c.delete("all")
        v_w, v_h = v_c.winfo_width(), v_c.winfo_height()
        if v_w < 50 or v_h < 50 or not v_arr:
            return
        v_n = len(v_arr)
        v_margen, v_arriba, v_abajo = 24, 26, 26
        v_bw = (v_w - 2 * v_margen) / v_n
        v_lo, v_hi = min(v_arr), max(v_arr)
        v_rango = v_hi - v_lo + 1
        v_base = v_h - v_abajo
        v_alto = v_h - v_arriba - v_abajo
        v_tam = max(7, min(13, int(v_bw / 3.2)))
        for v_i, v_v in enumerate(v_arr):
            v_x0 = v_margen + v_i * v_bw + v_bw * 0.08
            v_x1 = v_margen + (v_i + 1) * v_bw - v_bw * 0.08
            v_y0 = v_base - v_alto * (v_v - v_lo + 1) / v_rango
            v_rol = v_marcas.get(v_i, "normal")
            v_borde = "#ffffff" if v_rol in ("swap", "pivot", "key") else K_COLORES[v_rol]
            v_c.create_rectangle(v_x0, v_y0, v_x1, v_base, fill=K_COLORES[v_rol], outline=v_borde,
                               width=2 if v_borde == "#ffffff" else 1)
            v_c.create_text((v_x0 + v_x1) / 2, v_y0 - 9, text=str(v_v), fill=K_TXT,
                          font=("Segoe UI", v_tam, "bold"))
            v_c.create_text((v_x0 + v_x1) / 2, v_base + 12, text=str(v_i), fill=K_MUTED,
                          font=("Segoe UI", max(7, v_tam - 2)))

    # ---------- ejecucion ----------
    def _cancelar(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.corriendo = False

    def _marcar_boton(self, v_nombre):
        for v_n, v_b in self.botones_algo.items():
            v_b.config(relief="sunken" if v_n == v_nombre else "flat")

    def _preparar(self, v_nombre):
        self._cancelar()
        self.algo = v_nombre
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        v_trabajo = list(self.original)
        self.gen = K_ALGORITMOS[v_nombre](v_trabajo)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(v_nombre)
        self._marcar_boton(v_nombre)
        self.lbl_estado.config(text=f"{v_nombre}: inicial {self.original}")

    def iniciar(self, v_nombre):
        self._preparar(v_nombre)
        self.corriendo = True
        self.b_pausa.config(text="Pausar")
        self._tick()

    def _tick(self):
        if not self.corriendo:
            return
        if self._paso():
            v_delay = 1060 - self.vel.get() * 10
            self.after_id = self.after(v_delay, self._tick)

    def _paso(self):
        if self.gen is None:
            return False
        try:
            v_arr, v_marcas, v_fila, v_linea = next(self.gen)
        except StopIteration:
            self._terminar()
            return False
        self.dibujar(v_arr, v_marcas)
        self.resaltar(v_linea)
        if v_fila:
            self.pasos += 1
            v_ref, v_comp, v_acc = v_fila
            v_n = len(self.tabla.get_children())
            tags = ["par" if v_n % 2 == 0 else "impar"]
            if any(v_p in v_acc for v_p in ("ntercambio", "splazo", "nserta")):
                tags.append("mov")
            self.tabla.insert("", "end", values=(self.pasos, v_ref, v_comp, v_acc,
                                                 "[" + ", ".join(map(str, v_arr)) + "]"),
                              tags=tags)
            self.tabla.yview_moveto(1)
            self.lbl_estado.config(text=f"{self.algo}: paso {self.pasos}")
        return True

    def _terminar(self):
        self._cancelar()
        self.gen = None
        v_arr = self.estado[0]
        self.dibujar(v_arr, {v_i: "sorted" for v_i in range(len(v_arr))})
        self.resaltar(None)
        self.lbl_estado.config(text=f"{self.algo}: ordenado en {self.pasos} pasos")
        self.b_pausa.config(text="Pausar")

    def pausar(self):
        if self.gen is None:
            return
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        else:
            self.corriendo = True
            self.b_pausa.config(text="Pausar")
            self._tick()

    def un_paso(self):
        if self.gen is None:
            if self.algo is None:
                messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
                return
            self._preparar(self.algo)
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        self._paso()

    def reiniciar(self):
        self._cancelar()
        self.gen = None
        self.algo = None
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        self._marcar_boton(None)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(None)
        self.lbl_estado.config(text="Listo")
        self.b_pausa.config(text="Pausar")


if __name__ == "__main__":
    App().mainloop()
