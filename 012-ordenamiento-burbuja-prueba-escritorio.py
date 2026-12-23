import tkinter as tk
from tkinter import messagebox

# ---------- Colores ----------
K_COLOR_NORMAL = "#4A90D9"
K_COLOR_COMPARA = "#F5C518"
K_COLOR_INTERCAMBIO = "#E74C3C"
K_COLOR_ORDENADO = "#2ECC71"

# ---------- Estado global de la simulación ----------
v_estado = {
    "pasos": [],
    "indice": -1,
    "auto": False,
    "after_id": None,
}

v_widgets = {}


# =====================================================
#  LÓGICA: genera todos los pasos de la prueba de escritorio
# =====================================================
def arreglo_a_texto(v_arr):
    return " ".join(str(v_x) for v_x in v_arr)


def generar_pasos(v_datos):
    """Ejecuta burbuja y guarda cada paso para poder simularlo."""
    v_arr = list(v_datos)
    v_n = len(v_arr)
    v_pasos = []
    v_ordenados = set()
    v_total_intercambios = 0

    v_pasos.append({
        "arr": v_arr[:], "comp": (), "ordenados": set(), "color": K_COLOR_NORMAL,
        "texto": f"Arreglo original: {arreglo_a_texto(v_arr)}\n",
    })

    for v_i in range(v_n - 1):
        v_pasos.append({
            "arr": v_arr[:], "comp": (), "ordenados": set(v_ordenados),
            "color": K_COLOR_NORMAL,
            "texto": f"PASADA {v_i + 1}: i = {v_i}",
        })
        v_hubo_intercambio = False
        v_paso = 1

        for v_j in range(v_n - 1 - v_i):
            v_a, v_b = v_arr[v_j], v_arr[v_j + 1]
            if v_a > v_b:
                v_pasos.append({
                    "arr": v_arr[:], "comp": (v_j, v_j + 1), "ordenados": set(v_ordenados),
                    "color": K_COLOR_COMPARA,
                    "texto": f"  Paso {v_paso}: j = {v_j} -> {v_a} > {v_b} (verdadero) -> intercambiar",
                })
                v_arr[v_j], v_arr[v_j + 1] = v_arr[v_j + 1], v_arr[v_j]
                v_total_intercambios += 1
                v_hubo_intercambio = True
                v_pasos.append({
                    "arr": v_arr[:], "comp": (v_j, v_j + 1), "ordenados": set(v_ordenados),
                    "color": K_COLOR_INTERCAMBIO,
                    "texto": f"          arr[{v_j}] <-> arr[{v_j + 1}] -> {arreglo_a_texto(v_arr)}",
                })
            else:
                v_pasos.append({
                    "arr": v_arr[:], "comp": (v_j, v_j + 1), "ordenados": set(v_ordenados),
                    "color": K_COLOR_COMPARA,
                    "texto": f"  Paso {v_paso}: j = {v_j} -> {v_a} > {v_b} (falso) -> no intercambia",
                })
            v_paso += 1

        v_ordenados.add(v_n - 1 - v_i)
        if not v_hubo_intercambio:
            v_ordenados = set(range(v_n))
        v_pasos.append({
            "arr": v_arr[:], "comp": (), "ordenados": set(v_ordenados),
            "color": K_COLOR_NORMAL,
            "texto": f"  Resultado: {arreglo_a_texto(v_arr)}\n",
        })
        if not v_hubo_intercambio:
            v_pasos.append({
                "arr": v_arr[:], "comp": (), "ordenados": set(v_ordenados),
                "color": K_COLOR_NORMAL,
                "texto": "  No hubo intercambios -> el arreglo ya está ordenado\n",
            })
            break

    v_pasos.append({
        "arr": v_arr[:], "comp": (), "ordenados": set(range(v_n)), "color": K_COLOR_NORMAL,
        "texto": f"Total de intercambios: {v_total_intercambios}\n\n"
                 f"Arreglo ordenado: {arreglo_a_texto(v_arr)}",
    })
    return v_pasos


# =====================================================
#  DIBUJO: columnas verticales
# =====================================================
def dibujar_columnas(v_arr, v_comp, v_ordenados, v_color_comp):
    v_canvas = v_widgets["canvas"]
    v_canvas.delete("all")
    v_n = len(v_arr)
    if v_n == 0:
        return

    v_ancho = int(v_canvas["width"])
    v_alto = int(v_canvas["height"])
    v_margen = 30
    v_base = v_alto - 40
    v_max_alto = v_alto - 100
    v_maximo = max(v_arr)
    v_espacio = (v_ancho - 2 * v_margen) / v_n
    v_ancho_col = v_espacio * 0.7

    for v_k, v_valor in enumerate(v_arr):
        v_x0 = v_margen + v_k * v_espacio + (v_espacio - v_ancho_col) / 2
        v_x1 = v_x0 + v_ancho_col
        v_altura = (v_valor / v_maximo) * v_max_alto if v_maximo > 0 else 0
        v_y0 = v_base - v_altura

        if v_k in v_comp:
            v_color = v_color_comp
        elif v_k in v_ordenados:
            v_color = K_COLOR_ORDENADO
        else:
            v_color = K_COLOR_NORMAL

        v_canvas.create_rectangle(v_x0, v_y0, v_x1, v_base, fill=v_color, outline="black", width=2)
        v_canvas.create_text((v_x0 + v_x1) / 2, v_y0 - 12, text=str(v_valor),
                           font=("Arial", 14, "bold"))
        v_canvas.create_text((v_x0 + v_x1) / 2, v_base + 15, text=f"arr[{v_k}]",
                           font=("Arial", 10))
    v_canvas.create_line(v_margen - 10, v_base, v_ancho - v_margen + 10, v_base, width=2)


def mostrar_paso(v_i):
    v_paso = v_estado["pasos"][v_i]
    dibujar_columnas(v_paso["arr"], v_paso["comp"], v_paso["ordenados"], v_paso["color"])

    v_log = v_widgets["log"]
    v_log.config(state="normal")
    v_log.insert("end", v_paso["texto"] + "\n")
    v_log.see("end")
    v_log.config(state="disabled")

    v_widgets["estado"].config(text=f"Paso {v_i} de {len(v_estado['pasos']) - 1}")


# =====================================================
#  CONTROLES
# =====================================================
def leer_datos():
    v_texto = v_widgets["entrada"].get().replace(",", " ").split()
    try:
        v_datos = [int(v_x) for v_x in v_texto]
    except ValueError:
        messagebox.showerror("Error", "Escribe solo números enteros separados por espacios.")
        return None
    if len(v_datos) < 2:
        messagebox.showerror("Error", "Escribe al menos 2 números.")
        return None
    if min(v_datos) < 0:
        messagebox.showerror("Error", "Usa números enteros positivos.")
        return None
    if len(v_datos) > 15:
        messagebox.showerror("Error", "Máximo 15 números.")
        return None
    return v_datos


def pausar_auto():
    if v_estado["after_id"] is not None:
        v_widgets["ventana"].after_cancel(v_estado["after_id"])
        v_estado["after_id"] = None
    v_estado["auto"] = False
    v_widgets["btn_auto"].config(text="Automático")


def limpiar_log():
    v_widgets["log"].config(state="normal")
    v_widgets["log"].delete("1.0", "end")
    v_widgets["log"].config(state="disabled")


def iniciar():
    """Lee los datos, genera los pasos y muestra el estado inicial."""
    pausar_auto()
    v_datos = leer_datos()
    if v_datos is None:
        return
    v_estado["pasos"] = generar_pasos(v_datos)
    v_estado["indice"] = 0
    limpiar_log()
    mostrar_paso(0)


def siguiente():
    if not v_estado["pasos"]:
        iniciar()
        return
    if v_estado["indice"] < len(v_estado["pasos"]) - 1:
        v_estado["indice"] += 1
        mostrar_paso(v_estado["indice"])
    else:
        pausar_auto()


def ciclo_auto():
    if not v_estado["auto"]:
        return
    if v_estado["indice"] >= len(v_estado["pasos"]) - 1:
        pausar_auto()
        return
    siguiente()
    v_retraso = v_widgets["velocidad"].get()
    v_estado["after_id"] = v_widgets["ventana"].after(v_retraso, ciclo_auto)


def alternar_auto():
    if v_estado["auto"]:
        pausar_auto()
        return
    if not v_estado["pasos"]:
        iniciar()
        if not v_estado["pasos"]:
            return
    v_estado["auto"] = True
    v_widgets["btn_auto"].config(text="Pausar")
    ciclo_auto()


# =====================================================
#  INTERFAZ
# =====================================================
def crear_interfaz():
    v_ventana = tk.Tk()
    v_ventana.title("Ordenación Burbuja - Prueba de escritorio")
    v_widgets["ventana"] = v_ventana

    # Barra superior
    v_barra = tk.Frame(v_ventana)
    v_barra.pack(pady=8)

    tk.Label(v_barra, text="Datos:").pack(side="left")
    v_entrada = tk.Entry(v_barra, width=30)
    v_entrada.insert(0, "64 25 12 22 11")
    v_entrada.pack(side="left", padx=5)
    v_widgets["entrada"] = v_entrada

    tk.Button(v_barra, text="Iniciar / Reiniciar", command=iniciar).pack(side="left", padx=3)
    tk.Button(v_barra, text="Siguiente paso", command=siguiente).pack(side="left", padx=3)
    v_btn_auto = tk.Button(v_barra, text="Automático", command=alternar_auto)
    v_btn_auto.pack(side="left", padx=3)
    v_widgets["btn_auto"] = v_btn_auto

    # Velocidad
    v_vel = tk.Frame(v_ventana)
    v_vel.pack()
    tk.Label(v_vel, text="Pausa entre pasos (ms):").pack(side="left")
    v_velocidad = tk.Scale(v_vel, from_=100, to=2000, orient="horizontal", length=200)
    v_velocidad.set(800)
    v_velocidad.pack(side="left")
    v_widgets["velocidad"] = v_velocidad

    # Leyenda
    v_leyenda = tk.Frame(v_ventana)
    v_leyenda.pack(pady=4)
    for v_texto, v_color in [("Normal", K_COLOR_NORMAL), ("Comparando", K_COLOR_COMPARA),
                         ("Intercambio", K_COLOR_INTERCAMBIO), ("Ordenado", K_COLOR_ORDENADO)]:
        tk.Label(v_leyenda, width=2, bg=v_color).pack(side="left", padx=(10, 2))
        tk.Label(v_leyenda, text=v_texto).pack(side="left")

    # Canvas con columnas verticales
    v_canvas = tk.Canvas(v_ventana, width=700, height=360, bg="white",
                       highlightthickness=1, highlightbackground="gray")
    v_canvas.pack(padx=10, pady=5)
    v_widgets["canvas"] = v_canvas

    v_widgets["estado"] = tk.Label(v_ventana, text="Pulsa 'Iniciar / Reiniciar'",
                                 font=("Arial", 11, "bold"))
    v_widgets["estado"].pack()

    # Registro de la prueba de escritorio
    v_marco_log = tk.Frame(v_ventana)
    v_marco_log.pack(padx=10, pady=8, fill="both", expand=True)
    v_scroll = tk.Scrollbar(v_marco_log)
    v_scroll.pack(side="right", fill="y")
    v_log = tk.Text(v_marco_log, height=12, font=("Courier New", 10),
                  yscrollcommand=v_scroll.set, state="disabled")
    v_log.pack(side="left", fill="both", expand=True)
    v_scroll.config(command=v_log.yview)
    v_widgets["log"] = v_log

    return v_ventana


def main():
    v_ventana = crear_interfaz()
    iniciar()
    v_ventana.mainloop()


if __name__ == "__main__":
    main()
