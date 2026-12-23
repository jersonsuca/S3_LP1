
import tkinter as tk
from tkinter import ttk, messagebox

K_FONDO = "#FFF5FA"
K_ROSA = "#E6A4C4"
K_ROSA_OSCURO = "#C8759E"
K_LILA = "#C9B5E8"
K_MORADO = "#80618F"
K_TEXTO = "#59445F"
K_BLANCO = "#FFFFFF"
K_VERDE = "#A6CDBB"

v_platos_originales = [
    {"nombre": "Aji de gallina", "precio": 8, "unidades": 45},
    {"nombre": "Chairo", "precio": 5, "unidades": 60},
    {"nombre": "Trucha frita", "precio": 12, "unidades": 25},
    {"nombre": "Lomo saltado", "precio": 10, "unidades": 50},
    {"nombre": "Sopa de quinua", "precio": 4, "unidades": 70},
    {"nombre": "Pollo broaster", "precio": 9, "unidades": 40},
    {"nombre": "Cuy chactado", "precio": 25, "unidades": 8},
    {"nombre": "Tallarin saltado", "precio": 7, "unidades": 30}
]

for v_p in v_platos_originales:
    v_p["ingreso"] = v_p["precio"] * v_p["unidades"]


def clave(v_p):
    return (v_p["ingreso"], v_p["unidades"])


def burbuja(v_datos):
    v_lista = [v_p.copy() for v_p in v_datos]
    v_comparaciones = 0
    v_intercambios = 0
    v_pasadas = 0
    v_historial = []

    v_n = len(v_lista)

    for v_i in range(v_n - 1):
        v_bandera = False
        v_pasadas += 1

        for v_j in range(v_n - 1 - v_i):
            v_comparaciones += 1

            if clave(v_lista[v_j]) < clave(v_lista[v_j + 1]):
                v_lista[v_j], v_lista[v_j + 1] = v_lista[v_j + 1], v_lista[v_j]
                v_intercambios += 1
                v_bandera = True

        v_historial.append([v_p["nombre"] for v_p in v_lista])

        if not v_bandera:
            break

    return v_lista, v_comparaciones, v_intercambios, v_pasadas, v_historial


v_ranking, _, _, _, _ = burbuja(v_platos_originales)

v_mejor_caso = [v_p.copy() for v_p in v_ranking]
v_peor_caso = [v_p.copy() for v_p in reversed(v_ranking)]

v_escenarios = {
    "Original": v_platos_originales,
    "Mejor caso": v_mejor_caso,
    "Peor caso": v_peor_caso
}

v_raiz = tk.Tk()
v_raiz.title("Menu Studio | Comedor Universitario")
v_raiz.geometry("1250x850")
v_raiz.minsize(1050, 750)
v_raiz.configure(bg=K_FONDO)

v_estilo = ttk.Style()
v_estilo.theme_use("clam")

v_estilo.configure(
    "Treeview",
    background=K_BLANCO,
    foreground=K_TEXTO,
    rowheight=32,
    fieldbackground=K_BLANCO,
    font=("Segoe UI", 10)
)

v_estilo.configure(
    "Treeview.Heading",
    background=K_ROSA,
    foreground=K_TEXTO,
    font=("Segoe UI", 10, "bold")
)

v_estilo.map(
    "Treeview",
    background=[("selected", K_LILA)],
    foreground=[("selected", K_TEXTO)]
)

v_escenario_actual = "Original"
v_datos_actuales = []
v_resultado_actual = None

v_encabezado = tk.Frame(v_raiz, bg=K_FONDO)
v_encabezado.pack(fill="x", padx=25, pady=(18, 10))

tk.Label(
    v_encabezado,
    text="MENU STUDIO",
    font=("Segoe UI", 24, "bold"),
    bg=K_FONDO,
    fg=K_MORADO
).pack(anchor="w")

tk.Label(
    v_encabezado,
    text="Sistema de analisis de ingresos del comedor universitario",
    font=("Segoe UI", 11),
    bg=K_FONDO,
    fg=K_TEXTO
).pack(anchor="w")

v_barra = tk.Frame(v_raiz, bg=K_FONDO)
v_barra.pack(fill="x", padx=25, pady=8)

tk.Label(
    v_barra,
    text="Seleccionar escenario:",
    bg=K_FONDO,
    fg=K_TEXTO,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=(0, 12))


def boton_estilo(v_texto, v_comando, v_color=K_ROSA):
    return tk.Button(
        v_barra,
        text=v_texto,
        command=v_comando,
        bg=v_color,
        fg=K_TEXTO,
        activebackground=K_LILA,
        activeforeground=K_TEXTO,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=16,
        pady=8,
        cursor="hand2"
    )


v_contenido = tk.Frame(v_raiz, bg=K_FONDO)
v_contenido.pack(fill="both", expand=True, padx=25, pady=10)

v_tarjetas = tk.Frame(v_contenido, bg=K_FONDO)
v_tarjetas.pack(fill="x", pady=8)

v_valores_tarjetas = {}

def crear_tarjeta(v_titulo, v_clave_tarjeta):
    v_tarjeta = tk.Frame(
        v_tarjetas,
        bg=K_BLANCO,
        highlightbackground=K_ROSA,
        highlightthickness=1
    )
    v_tarjeta.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        v_tarjeta,
        text=v_titulo,
        bg=K_BLANCO,
        fg=K_MORADO,
        font=("Segoe UI", 10, "bold")
    ).pack(pady=(12, 4))

    v_valor = tk.Label(
        v_tarjeta,
        text="0",
        bg=K_BLANCO,
        fg=K_ROSA_OSCURO,
        font=("Segoe UI", 19, "bold")
    )
    v_valor.pack(pady=(0, 12))

    v_valores_tarjetas[v_clave_tarjeta] = v_valor


crear_tarjeta("INGRESO TOTAL", "total")
crear_tarjeta("PROMEDIO", "promedio")
crear_tarjeta("UNIDADES VENDIDAS", "unidades")
crear_tarjeta("PLATOS SOBRE PROMEDIO", "superiores")

v_graficos = tk.Frame(v_contenido, bg=K_FONDO)
v_graficos.pack(fill="x", pady=12)

def crear_grafico(v_titulo):
    v_marco = tk.Frame(
        v_graficos,
        bg=K_BLANCO,
        highlightbackground=K_ROSA,
        highlightthickness=1
    )
    v_marco.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        v_marco,
        text=v_titulo,
        bg=K_BLANCO,
        fg=K_MORADO,
        font=("Segoe UI", 11, "bold")
    ).pack(pady=8)

    v_canvas = tk.Canvas(
        v_marco,
        bg=K_BLANCO,
        height=245,
        highlightthickness=0
    )
    v_canvas.pack(fill="both", expand=True, padx=8, pady=5)

    return v_canvas


v_grafico_ingresos = crear_grafico("INGRESOS POR PLATO (S/)")
v_grafico_unidades = crear_grafico("UNIDADES VENDIDAS")

def dibujar_barras(v_canvas, v_datos, v_campo, v_color, v_prefijo=""):
    v_canvas.delete("all")

    v_ancho = v_canvas.winfo_width()
    if v_ancho < 100:
        v_ancho = 520

    v_alto = 245
    v_maximo = max((v_p[v_campo] for v_p in v_datos), default=1)
    v_maximo = max(v_maximo, 1)

    for v_i, v_p in enumerate(v_datos):
        v_y = 12 + v_i * 29

        v_nombre = v_p["nombre"]
        v_valor = v_p[v_campo]

        v_canvas.create_text(
            5, v_y + 8,
            text=v_nombre,
            anchor="w",
            fill=K_TEXTO,
            font=("Segoe UI", 8)
        )

        v_inicio = 145
        v_fin = v_ancho - 55
        v_longitud = (v_valor / v_maximo) * (v_fin - v_inicio)

        v_canvas.create_rectangle(
            v_inicio, v_y,
            v_fin, v_y + 17,
            fill="#F5EAF1",
            outline=""
        )

        v_canvas.create_rectangle(
            v_inicio, v_y,
            v_inicio + v_longitud, v_y + 17,
            fill=v_color,
            outline=""
        )

        v_canvas.create_text(
            v_ancho - 43, v_y + 8,
            text=f"{v_prefijo}{v_valor}",
            anchor="w",
            fill=K_MORADO,
            font=("Segoe UI", 8, "bold")
        )


v_zona_inferior = tk.Frame(v_contenido, bg=K_FONDO)
v_zona_inferior.pack(fill="both", expand=True, pady=8)

v_marco_tabla = tk.Frame(
    v_zona_inferior,
    bg=K_BLANCO,
    highlightbackground=K_ROSA,
    highlightthickness=1
)
v_marco_tabla.pack(side="left", fill="both", expand=True, padx=(5, 8))

tk.Label(
    v_marco_tabla,
    text="RANKING DE PLATOS",
    bg=K_BLANCO,
    fg=K_MORADO,
    font=("Segoe UI", 12, "bold")
).pack(pady=10)

v_columnas = ("puesto", "plato", "precio", "unidades", "ingreso")

v_tabla = ttk.Treeview(
    v_marco_tabla,
    columns=v_columnas,
    show="headings",
    height=8
)

v_tabla.heading("puesto", text="Puesto")
v_tabla.heading("plato", text="Plato")
v_tabla.heading("precio", text="Precio")
v_tabla.heading("unidades", text="Unidades")
v_tabla.heading("ingreso", text="Ingreso")

v_tabla.column("puesto", width=55, anchor="center")
v_tabla.column("plato", width=155)
v_tabla.column("precio", width=75, anchor="center")
v_tabla.column("unidades", width=85, anchor="center")
v_tabla.column("ingreso", width=90, anchor="center")

v_tabla.pack(fill="both", expand=True, padx=10, pady=5)

v_marco_lateral = tk.Frame(
    v_zona_inferior,
    bg=K_BLANCO,
    highlightbackground=K_ROSA,
    highlightthickness=1,
    width=350
)
v_marco_lateral.pack(side="right", fill="both", padx=5)
v_marco_lateral.pack_propagate(False)

tk.Label(
    v_marco_lateral,
    text="ANALISIS DEL ALGORITMO",
    bg=K_BLANCO,
    fg=K_MORADO,
    font=("Segoe UI", 11, "bold")
).pack(pady=(12, 8))

v_contadores = tk.Label(
    v_marco_lateral,
    text="",
    bg=K_BLANCO,
    fg=K_TEXTO,
    justify="left",
    font=("Segoe UI", 10),
    padx=15
)
v_contadores.pack(anchor="w", pady=5)

tk.Label(
    v_marco_lateral,
    text="BUSQUEDA SECUENCIAL",
    bg=K_BLANCO,
    fg=K_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 5))

v_entrada = tk.Entry(
    v_marco_lateral,
    font=("Segoe UI", 10),
    bg=K_FONDO,
    fg=K_TEXTO,
    relief="flat"
)
v_entrada.pack(fill="x", padx=15, ipady=7)

v_resultado_busqueda = tk.Label(
    v_marco_lateral,
    text="Escribe el nombre de un plato.",
    bg=K_BLANCO,
    fg=K_TEXTO,
    wraplength=300,
    justify="left",
    font=("Segoe UI", 9)
)
v_resultado_busqueda.pack(fill="x", padx=15, pady=8)


def buscar_plato():
    v_nombre = v_entrada.get().strip().lower()

    if not v_nombre:
        messagebox.showwarning("Busqueda", "Escribe un nombre.")
        return

    for v_i, v_p in enumerate(v_platos_originales):
        if v_p["nombre"].lower() == v_nombre:
            v_resultado_busqueda.config(
                text=f"Plato encontrado: {v_p['nombre']}\n"
                     f"Puesto original: {v_i + 1}\n"
                     f"Ingreso: S/ {v_p['ingreso']}",
                fg=K_MORADO
            )
            return

    v_resultado_busqueda.config(
        text="El plato no existe en la lista.",
        fg=K_ROSA_OSCURO
    )


tk.Button(
    v_marco_lateral,
    text="BUSCAR PLATO",
    command=buscar_plato,
    bg=K_ROSA,
    fg=K_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)


def buscar_menor():
    v_ordenados = burbuja(v_platos_originales)[0]

    for v_i, v_p in enumerate(v_ordenados):
        if v_p["ingreso"] < 250:
            v_resultado_busqueda.config(
                text=f"Primer plato con ingreso menor a S/ 250:\n"
                     f"{v_p['nombre']}\n"
                     f"Ingreso: S/ {v_p['ingreso']}\n"
                     f"Puesto: {v_i + 1}",
                fg=K_MORADO
            )
            return


tk.Button(
    v_marco_lateral,
    text="BUSCAR INGRESO MENOR A S/ 250",
    command=buscar_menor,
    bg=K_LILA,
    fg=K_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)

tk.Label(
    v_marco_lateral,
    text="INTERPRETACION",
    bg=K_BLANCO,
    fg=K_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 4))

v_interpretacion = tk.Label(
    v_marco_lateral,
    text="",
    bg=K_BLANCO,
    fg=K_TEXTO,
    font=("Segoe UI", 9),
    justify="left",
    wraplength=315,
    padx=12
)
v_interpretacion.pack(fill="x", pady=5)


def actualizar(v_nombre):
    global v_escenario_actual, v_datos_actuales, v_resultado_actual

    v_escenario_actual = v_nombre

    if v_nombre == "Original":
        v_datos = [v_p.copy() for v_p in v_platos_originales]
    else:
        v_datos = [v_p.copy() for v_p in v_escenarios[v_nombre]]

    v_ordenados, v_comp, v_inter, v_pasadas, v_historial = burbuja(v_datos)

    v_datos_actuales = v_ordenados
    v_resultado_actual = (v_comp, v_inter, v_pasadas)

    v_total = sum(v_p["ingreso"] for v_p in v_platos_originales)
    v_promedio = v_total / len(v_platos_originales)
    v_unidades = sum(v_p["unidades"] for v_p in v_platos_originales)

    v_superiores = sum(
        1 for v_p in v_platos_originales
        if v_p["ingreso"] > v_promedio
    )

    v_valores_tarjetas["total"].config(text=f"S/ {v_total}")
    v_valores_tarjetas["promedio"].config(text=f"S/ {v_promedio:.2f}")
    v_valores_tarjetas["unidades"].config(text=str(v_unidades))
    v_valores_tarjetas["superiores"].config(text=str(v_superiores))

    for v_item in v_tabla.get_children():
        v_tabla.delete(v_item)

    for v_i, v_p in enumerate(v_ordenados):
        v_tabla.insert(
            "",
            "end",
            values=(
                v_i + 1,
                v_p["nombre"],
                f"S/ {v_p['precio']}",
                v_p["unidades"],
                f"S/ {v_p['ingreso']}"
            )
        )

    dibujar_barras(
        v_grafico_ingresos,
        v_ordenados,
        "ingreso",
        K_ROSA_OSCURO,
        "S/"
    )

    dibujar_barras(
        v_grafico_unidades,
        v_ordenados,
        "unidades",
        K_MORADO
    )

    v_contadores.config(
        text=f"Escenario: {v_nombre}\n\n"
             f"Comparaciones: {v_comp}\n"
             f"Intercambios: {v_inter}\n"
             f"Pasadas: {v_pasadas}\n\n"
             f"Orden: mayor a menor\n"
             f"Criterio: ingreso y unidades"
    )

    if v_nombre == "Original":
        v_texto = (
            "Se necesitan intercambios para ordenar los platos. "
            "El algoritmo organiza los ingresos de mayor a menor."
        )
    elif v_nombre == "Mejor caso":
        v_texto = (
            "Los platos ya están ordenados. La bandera detecta "
            "que no existen cambios y detiene el algoritmo "
            "en la primera pasada."
        )
    else:
        v_texto = (
            "Los platos están invertidos. El algoritmo necesita "
            "el máximo número de comparaciones e intercambios "
            "para recuperar el orden."
        )

    v_interpretacion.config(text=v_texto)

    v_entrada.delete(0, tk.END)
    v_resultado_busqueda.config(
        text="Escribe el nombre de un plato.",
        fg=K_TEXTO
    )


boton_estilo(
    "Original",
    lambda: actualizar("Original")
).pack(side="left", padx=4)

boton_estilo(
    "Mejor caso",
    lambda: actualizar("Mejor caso"),
    K_LILA
).pack(side="left", padx=4)

boton_estilo(
    "Peor caso",
    lambda: actualizar("Peor caso"),
    "#E9B6C9"
).pack(side="left", padx=4)

v_pie = tk.Label(
    v_raiz,
    text="MENU STUDIO  |  Algoritmos de ordenamiento  |  Burbuja con bandera",
    bg=K_FONDO,
    fg=K_MORADO,
    font=("Segoe UI", 9, "italic")
)
v_pie.pack(pady=10)

actualizar("Original")

v_raiz.after(
    200,
    lambda: actualizar(v_escenario_actual)
)

v_raiz.mainloop()
