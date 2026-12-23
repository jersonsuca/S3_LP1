
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================================
# CONFIGURACION GENERAL
# =====================================================

K_FONDO = "#FFF5FA"
K_BLANCO = "#FFFFFF"
K_ROSA = "#D98CB5"
K_ROSA_OSCURO = "#B96794"
K_LILA = "#C7A9D8"
K_LILA_CLARO = "#F0E5F3"
K_TEXTO = "#754A68"
K_GRIS = "#A58C9D"
K_VERDE = "#A8C9B5"

v_raiz = tk.Tk()
v_raiz.title("Sort Studio | Laboratorio de Ordenamiento")
v_raiz.geometry("1150x780")
v_raiz.minsize(950, 680)
v_raiz.configure(bg=K_FONDO)

v_datos = []
v_pasos = None
v_ejecutando = False
v_velocidad = 600
v_after_id = None

v_ultimo_arreglo = []
v_ultimos_activos = ()

# =====================================================
# FUNCIONES GENERALES
# =====================================================

def formato(v_a):
    return "[" + ", ".join(map(str, v_a)) + "]"


def evento(v_mensaje, v_a, v_activos=()):
    yield v_mensaje, v_a.copy(), v_activos


def escribir(v_mensaje):
    v_consola.config(state="normal")
    v_consola.insert("end", v_mensaje + "\n")
    v_consola.see("end")
    v_consola.config(state="disabled")


def limpiar_consola():
    v_consola.config(state="normal")
    v_consola.delete("1.0", "end")
    v_consola.config(state="disabled")


def cancelar_evento():
    global v_after_id

    if v_after_id is not None:
        v_raiz.after_cancel(v_after_id)
        v_after_id = None


# =====================================================
# 1. METODO DE SELECCION
# =====================================================

def seleccion(v_a):
    v_n = len(v_a)

    for v_i in range(v_n - 1):
        v_m = v_i

        yield from evento(
            f"\nPASADA {v_i+1}: i = {v_i}. "
            f"Menor inicial = {v_a[v_m]}",
            v_a, (v_m,)
        )

        for v_j in range(v_i + 1, v_n):

            v_mensaje = (
                f"j = {v_j}: datos[{v_j}] = {v_a[v_j]} "
                f"< datos[{v_m}] = {v_a[v_m]}?"
            )

            if v_a[v_j] < v_a[v_m]:
                v_m = v_j
                v_mensaje += f" SI. Nuevo menor = {v_a[v_m]}, posicion {v_m}"
            else:
                v_mensaje += " NO."

            yield from evento(v_mensaje, v_a, (v_j, v_m))

        if v_m != v_i:
            v_a[v_i], v_a[v_m] = v_a[v_m], v_a[v_i]

            yield from evento(
                f"Intercambio: datos[{v_i}] <-> datos[{v_m}]",
                v_a, (v_i, v_m)
            )
        else:
            yield from evento(
                "El menor ya esta en su posicion. No hay intercambio.",
                v_a, (v_i,)
            )

        yield from evento(
            "Resultado de la pasada: " + formato(v_a), v_a
        )


# =====================================================
# 2. METODO BURBUJA
# =====================================================

def burbuja(v_a):
    v_n = len(v_a)

    for v_i in range(v_n - 1):
        v_cambio = False

        yield from evento(
            f"\nPASADA {v_i+1}: j varia de 0 a {v_n-2-v_i}",
            v_a
        )

        for v_j in range(v_n - 1 - v_i):

            v_mensaje = (
                f"j = {v_j}: datos[{v_j}] = {v_a[v_j]} "
                f"> datos[{v_j+1}] = {v_a[v_j+1]}?"
            )

            if v_a[v_j] > v_a[v_j+1]:
                v_a[v_j], v_a[v_j+1] = v_a[v_j+1], v_a[v_j]
                v_cambio = True

                v_mensaje += (
                    " SI. Intercambio -> " + formato(v_a)
                )
            else:
                v_mensaje += " NO. No se intercambia."

            yield from evento(v_mensaje, v_a, (v_j, v_j+1))

        yield from evento(
            "Resultado de la pasada: " + formato(v_a), v_a
        )

        if not v_cambio:
            yield from evento(
                "No hubo intercambios. El arreglo ya esta ordenado.",
                v_a
            )
            break


# =====================================================
# 3. METODO DE INSERCION
# =====================================================

def insercion(v_a):
    v_n = len(v_a)

    for v_i in range(1, v_n):
        v_temp = v_a[v_i]
        v_j = v_i

        yield from evento(
            f"\nPASADA {v_i}: temp = {v_temp}, posicion = {v_i}",
            v_a, (v_i,)
        )

        while v_j > 0:

            v_mensaje = (
                f"datos[{v_j-1}] = {v_a[v_j-1]} > temp = {v_temp}?"
            )

            if v_a[v_j-1] > v_temp:
                v_mensaje += f" SI. Desplaza {v_a[v_j-1]} a la derecha."

                v_a[v_j] = v_a[v_j-1]

                yield from evento(
                    v_mensaje, v_a, (v_j-1, v_j)
                )

                v_j -= 1

                yield from evento(
                    "Estado actual: " + formato(v_a), v_a
                )

            else:
                v_mensaje += " NO. Se detiene el desplazamiento."

                yield from evento(
                    v_mensaje, v_a, (v_j-1,)
                )
                break

        v_a[v_j] = v_temp

        yield from evento(
            f"Se inserta {v_temp} en la posicion {v_j}",
            v_a, (v_j,)
        )

        yield from evento(
            "Resultado: " + formato(v_a), v_a
        )


# =====================================================
# 4. METODO SHELL SORT
# =====================================================

def shell(v_a):
    v_n = len(v_a)
    v_gap = v_n // 2
    v_pasada = 1

    while v_gap > 0:

        yield from evento(
            f"\nPASADA {v_pasada}: INCREMENTO (GAP) = {v_gap}",
            v_a
        )

        for v_i in range(v_gap, v_n):

            v_temp = v_a[v_i]
            v_j = v_i

            yield from evento(
                f"\ni = {v_i}, temp = {v_temp}",
                v_a, (v_i,)
            )

            while v_j >= v_gap:

                v_indice = v_j - v_gap

                v_mensaje = (
                    f"datos[{v_indice}] = {v_a[v_indice]} "
                    f"> temp = {v_temp}?"
                )

                if v_a[v_indice] > v_temp:

                    v_mensaje += (
                        f" SI. Desplaza {v_a[v_indice]} "
                        f"a la posicion {v_j}."
                    )

                    v_a[v_j] = v_a[v_indice]

                    yield from evento(
                        v_mensaje, v_a, (v_indice, v_j)
                    )

                    v_j -= v_gap

                    yield from evento(
                        "Estado actual: " + formato(v_a), v_a
                    )

                else:
                    v_mensaje += " NO."
                    yield from evento(
                        v_mensaje, v_a, (v_indice,)
                    )
                    break

            v_a[v_j] = v_temp

            yield from evento(
                f"Se inserta {v_temp} en la posicion {v_j}",
                v_a, (v_j,)
            )

        yield from evento(
            f"Resultado de la pasada {v_pasada}: {formato(v_a)}",
            v_a
        )

        v_gap //= 2
        v_pasada += 1


# =====================================================
# 5. METODO QUICK SORT
# =====================================================

def particion(v_a, v_inicio, v_fin):

    v_pivote = v_a[v_fin]
    v_i = v_inicio - 1

    yield from evento(
        f"\nPARTICION [{v_inicio}...{v_fin}]",
        v_a
    )

    yield from evento(
        f"Pivote = datos[{v_fin}] = {v_pivote}",
        v_a, (v_fin,)
    )

    for v_j in range(v_inicio, v_fin):

        v_mensaje = (
            f"j = {v_j}: datos[{v_j}] = {v_a[v_j]} "
            f"<= pivote ({v_pivote})?"
        )

        if v_a[v_j] <= v_pivote:

            v_i += 1

            if v_i != v_j:
                v_a[v_i], v_a[v_j] = v_a[v_j], v_a[v_i]
                v_mensaje += (
                    f" SI. i = {v_i}. Intercambio."
                )
            else:
                v_mensaje += (
                    f" SI. i = {v_i}. Sin intercambio."
                )

        else:
            v_mensaje += " NO."

        yield from evento(
            v_mensaje, v_a, (v_j, v_i, v_fin)
        )

    v_p = v_i + 1

    yield from evento(
        f"P = i + 1 = {v_i} + 1 = {v_p}",
        v_a, (v_p,)
    )

    v_a[v_p], v_a[v_fin] = v_a[v_fin], v_a[v_p]

    yield from evento(
        f"Intercambio final: datos[{v_p}] <-> datos[{v_fin}]",
        v_a, (v_p, v_fin)
    )

    yield from evento(
        "Resultado de la particion: " + formato(v_a),
        v_a, (v_p,)
    )

    return v_p


def quickSort(v_a, v_inicio, v_fin):

    if v_inicio < v_fin:

        v_p = yield from particion(v_a, v_inicio, v_fin)

        yield from evento(
            f"\nSubarreglo izquierdo: [{v_inicio}...{v_p-1}]",
            v_a
        )

        yield from quickSort(v_a, v_inicio, v_p - 1)

        yield from evento(
            f"\nSubarreglo derecho: [{v_p+1}...{v_fin}]",
            v_a
        )

        yield from quickSort(v_a, v_p + 1, v_fin)


# =====================================================
# VISUALIZACION DE BARRAS
# =====================================================

def dibujar_barras(v_a, v_activos=()):

    v_lienzo.delete("all")

    if not v_a:
        return

    v_ancho = v_lienzo.winfo_width()
    v_alto = v_lienzo.winfo_height()

    if v_ancho < 100:
        v_ancho = 600

    if v_alto < 100:
        v_alto = 250

    v_maximo = max(abs(v_x) for v_x in v_a) or 1

    v_espacio = v_ancho / len(v_a)
    v_centro = v_alto * 0.68

    v_margen = 30
    v_altura_maxima = v_alto * 0.53

    # Linea de referencia

    v_lienzo.create_line(
        0, v_centro, v_ancho, v_centro,
        fill="#E9D8E8",
        width=2
    )

    for v_i, v_valor in enumerate(v_a):

        v_x1 = v_i * v_espacio + 5
        v_x2 = (v_i + 1) * v_espacio - 5

        v_altura = (
            abs(v_valor) / v_maximo * v_altura_maxima
        )

        if v_valor >= 0:
            v_y1 = v_centro - v_altura
            v_y2 = v_centro
        else:
            v_y1 = v_centro
            v_y2 = v_centro + v_altura

        v_color = K_ROSA if v_i in v_activos else K_LILA

        v_lienzo.create_rectangle(
            v_x1, v_y1, v_x2, v_y2,
            fill=v_color,
            outline=""
        )

        # Valor de la barra

        v_lienzo.create_text(
            (v_x1+v_x2)/2,
            v_y1 - 12 if v_valor >= 0 else v_y2 + 12,
            text=str(v_valor),
            fill=K_TEXTO,
            font=("Arial", 10, "bold")
        )

        # Indice

        v_lienzo.create_text(
            (v_x1+v_x2)/2,
            v_alto - 15,
            text=str(v_i),
            fill=K_GRIS,
            font=("Arial", 9)
        )

    v_lienzo.create_text(
        10, 10,
        text="INDICES",
        anchor="nw",
        fill=K_GRIS,
        font=("Arial", 8, "bold")
    )


# =====================================================
# CONTROL DE LA ANIMACION
# =====================================================

def siguiente():

    global v_ejecutando, v_after_id
    global v_ultimo_arreglo, v_ultimos_activos

    v_after_id = None

    if not v_ejecutando:
        return

    try:

        v_mensaje, v_arreglo, v_activos = next(v_pasos)

        escribir(v_mensaje)

        v_ultimo_arreglo = v_arreglo.copy()
        v_ultimos_activos = v_activos

        dibujar_barras(v_arreglo, v_activos)

        v_after_id = v_raiz.after(
            v_velocidad,
            siguiente
        )

    except StopIteration:

        v_ejecutando = False

        v_ultimo_arreglo = v_datos.copy()
        v_ultimos_activos = ()

        escribir("\n" + "=" * 45)
        escribir("ORDENAMIENTO COMPLETADO")
        escribir("=" * 45)

        escribir(
            "Resultado final: " + formato(v_datos)
        )

        dibujar_barras(v_datos)

        v_estado.config(
            text="ORDENAMIENTO FINALIZADO",
            fg=K_VERDE
        )


# =====================================================
# INICIAR ORDENAMIENTO
# =====================================================

def iniciar():

    global v_datos, v_pasos, v_ejecutando
    global v_ultimo_arreglo, v_ultimos_activos

    if v_ejecutando:
        return

    cancelar_evento()

    try:

        v_texto = v_entrada.get().strip()

        if not v_texto:
            raise ValueError

        v_valores = [
            v_x.strip()
            for v_x in v_texto.split(",")
        ]

        if any(not v_x for v_x in v_valores):
            raise ValueError

        v_datos = [int(v_x) for v_x in v_valores]

        if len(v_datos) > 100:
            messagebox.showerror(
                "Limite excedido",
                "El maximo permitido es de 100 numeros."
            )
            return

    except ValueError:

        messagebox.showerror(
            "Error de entrada",
            "Ingresa numeros enteros separados por comas."
        )
        return

    limpiar_consola()

    v_ultimo_arreglo = v_datos.copy()
    v_ultimos_activos = ()

    escribir("=" * 45)
    escribir("          PRUEBA DE ESCRITORIO")
    escribir("=" * 45)

    escribir("\nDATOS GENERALES:")

    escribir(
        "Cantidad de elementos: " + str(len(v_datos))
    )

    escribir(
        "Indices: " + ", ".join(
            f"datos[{v_i}] = {v_x}"
            for v_i, v_x in enumerate(v_datos)
        )
    )

    escribir(
        "\nArreglo inicial: " + formato(v_datos)
    )

    v_metodo = v_opcion.get()

    if v_metodo == "Seleccion":
        v_pasos = seleccion(v_datos)

    elif v_metodo == "Burbuja":
        v_pasos = burbuja(v_datos)

    elif v_metodo == "Insercion":
        v_pasos = insercion(v_datos)

    elif v_metodo == "Shell":
        v_pasos = shell(v_datos)

    elif v_metodo == "Quick Sort":
        v_pasos = quickSort(
            v_datos, 0, len(v_datos) - 1
        )

    v_ejecutando = True

    v_estado.config(
        text="ORDENAMIENTO EN EJECUCION",
        fg=K_ROSA_OSCURO
    )

    siguiente()


# =====================================================
# DETENER ORDENAMIENTO
# =====================================================

def detener():

    global v_ejecutando

    if v_ejecutando:

        v_ejecutando = False
        cancelar_evento()

        escribir("\nPROCESO DETENIDO.")

        v_estado.config(
            text="PROCESO DETENIDO",
            fg=K_ROSA_OSCURO
        )


# =====================================================
# REINICIAR
# =====================================================

def reiniciar():

    global v_ejecutando, v_pasos
    global v_datos, v_ultimo_arreglo, v_ultimos_activos

    v_ejecutando = False

    cancelar_evento()

    v_pasos = None
    v_datos = []

    v_ultimo_arreglo = []
    v_ultimos_activos = ()

    limpiar_consola()

    dibujar_barras([])

    escribir(
        "Ingresa los datos y selecciona un metodo."
    )

    v_estado.config(
        text="ESPERANDO DATOS",
        fg=K_GRIS
    )


# =====================================================
# VELOCIDAD
# =====================================================

def cambiar_velocidad(v_valor):

    global v_velocidad

    v_velocidad = int(float(v_valor))


# =====================================================
# INTERFAZ GRAFICA
# =====================================================

# ESTILOS

v_estilo = ttk.Style()

v_estilo.theme_use("clam")

v_estilo.configure(
    "TRadiobutton",
    background=K_BLANCO,
    foreground=K_TEXTO,
    font=("Arial", 10),
    padding=5
)

v_estilo.map(
    "TRadiobutton",
    foreground=[("selected", K_ROSA_OSCURO)],
    background=[("active", K_LILA_CLARO)]
)

# ENCABEZADO

v_encabezado = tk.Frame(
    v_raiz,
    bg=K_FONDO
)

v_encabezado.pack(
    fill="x",
    pady=(18, 12)
)

tk.Label(
    v_encabezado,
    text="SORT STUDIO",
    bg=K_FONDO,
    fg=K_ROSA_OSCURO,
    font=("Georgia", 27, "bold")
).pack()

tk.Label(
    v_encabezado,
    text="Laboratorio de algoritmos de ordenamiento",
    bg=K_FONDO,
    fg=K_TEXTO,
    font=("Arial", 10)
).pack(pady=3)


# PANEL PRINCIPAL

v_principal = tk.Frame(
    v_raiz,
    bg=K_FONDO
)

v_principal.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


# =====================================================
# MENU LATERAL
# =====================================================

v_izquierda = tk.Frame(
    v_principal,
    bg=K_BLANCO,
    padx=18,
    pady=16,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

v_izquierda.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)

tk.Label(
    v_izquierda,
    text="METODOS",
    bg=K_BLANCO,
    fg=K_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 12))


v_opcion = tk.StringVar(value="Seleccion")

for v_nombre in [
    "Seleccion",
    "Burbuja",
    "Insercion",
    "Shell",
    "Quick Sort"
]:

    ttk.Radiobutton(
        v_izquierda,
        text=v_nombre,
        variable=v_opcion,
        value=v_nombre
    ).pack(anchor="w", pady=4)


# ENTRADA DE DATOS

tk.Label(
    v_izquierda,
    text="INGRESA TUS DATOS",
    bg=K_BLANCO,
    fg=K_ROSA_OSCURO,
    font=("Arial", 10, "bold")
).pack(
    anchor="w",
    pady=(25, 7)
)

v_entrada = tk.Entry(
    v_izquierda,
    width=24,
    font=("Arial", 11),
    bg=K_FONDO,
    fg=K_TEXTO,
    relief="flat",
    insertbackground=K_ROSA_OSCURO
)

v_entrada.pack(
    pady=5,
    ipady=8
)

v_entrada.insert(
    0,
    "64, 25, 12, 22, 11"
)

tk.Label(
    v_izquierda,
    text="Separados por comas",
    bg=K_BLANCO,
    fg=K_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# BOTONES

def crear_boton(v_texto, v_color, v_comando, fg=K_BLANCO):

    return tk.Button(
        v_izquierda,
        text=v_texto,
        bg=v_color,
        fg=fg,
        activebackground=v_color,
        activeforeground=K_BLANCO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Arial", 9, "bold"),
        command=v_comando,
        pady=10
    )


crear_boton(
    "INICIAR ORDENAMIENTO",
    K_ROSA,
    iniciar
).pack(
    fill="x",
    pady=(22, 7)
)

crear_boton(
    "DETENER",
    K_LILA,
    detener
).pack(
    fill="x",
    pady=5
)

crear_boton(
    "REINICIAR",
    "#E9D8E8",
    reiniciar,
    K_TEXTO
).pack(
    fill="x",
    pady=5
)


# CONTROL DE VELOCIDAD

tk.Label(
    v_izquierda,
    text="VELOCIDAD DE ANIMACION",
    bg=K_BLANCO,
    fg=K_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 8)
)

v_escala = ttk.Scale(
    v_izquierda,
    from_=100,
    to=1500,
    orient="horizontal",
    command=cambiar_velocidad
)

v_escala.set(600)

v_escala.pack(
    fill="x",
    pady=5
)

tk.Label(
    v_izquierda,
    text="Rapida                    Lenta",
    bg=K_BLANCO,
    fg=K_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# ESTADO

tk.Label(
    v_izquierda,
    text="ESTADO DEL PROCESO",
    bg=K_BLANCO,
    fg=K_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 7)
)

v_estado = tk.Label(
    v_izquierda,
    text="ESPERANDO DATOS",
    bg=K_BLANCO,
    fg=K_GRIS,
    font=("Arial", 8, "bold")
)

v_estado.pack(anchor="w")


# PANEL DERECHO

v_derecha = tk.Frame(
    v_principal,
    bg=K_FONDO
)

v_derecha.pack(
    side="right",
    fill="both",
    expand=True
)


# VISUALIZACION

tk.Label(
    v_derecha,
    text="VISUALIZACION EN BARRAS",
    bg=K_FONDO,
    fg=K_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(0, 8)
)


v_marco_grafico = tk.Frame(
    v_derecha,
    bg=K_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

v_marco_grafico.pack(
    fill="x"
)

v_lienzo = tk.Canvas(
    v_marco_grafico,
    bg=K_BLANCO,
    height=270,
    highlightthickness=0
)

v_lienzo.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# PRUEBA DE ESCRITORIO

tk.Label(
    v_derecha,
    text="PRUEBA DE ESCRITORIO",
    bg=K_FONDO,
    fg=K_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(15, 8)
)


v_marco_consola = tk.Frame(
    v_derecha,
    bg=K_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

v_marco_consola.pack(
    fill="both",
    expand=True
)

v_consola = tk.Text(
    v_marco_consola,
    bg=K_BLANCO,
    fg=K_TEXTO,
    font=("Consolas", 10),
    relief="flat",
    wrap="word",
    padx=12,
    pady=12,
    spacing1=3,
    spacing3=3,
    state="disabled"
)

v_barra_scroll = ttk.Scrollbar(
    v_marco_consola,
    orient="vertical",
    command=v_consola.yview
)

v_consola.configure(
    yscrollcommand=v_barra_scroll.set
)

v_barra_scroll.pack(
    side="right",
    fill="y"
)

v_consola.pack(
    side="left",
    fill="both",
    expand=True
)


# REDIBUJAR AL CAMBIAR EL TAMANO DE VENTANA

def redibujar(v_event):

    if v_ultimo_arreglo:
        dibujar_barras(
            v_ultimo_arreglo,
            v_ultimos_activos
        )


v_lienzo.bind(
    "<Configure>",
    redibujar
)


# MENSAJE INICIAL

escribir(
    "Ingresa los datos y selecciona un metodo."
)

v_raiz.after(
    200,
    lambda: dibujar_barras([])
)

# INICIAR APLICACION

v_raiz.mainloop()

