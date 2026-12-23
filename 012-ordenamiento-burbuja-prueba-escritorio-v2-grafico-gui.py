import tkinter as tk
from tkinter import messagebox

K_NUMEROS_INICIALES = "64 25 12 22 11"

# ---------------------------------------------------------------
# PALETA DE COLORES (rosa / celeste / morado)
# ---------------------------------------------------------------
K_FONDO        = "#f7f0fb"   # lila muy claro
K_TITULO       = "#6a1b9a"   # morado
K_BARRA_NORMAL = "#8e44ad"   # morado medio
K_BARRA_COMP   = "#4fc3f7"   # celeste
K_BARRA_INTER  = "#ec407a"   # rosa
K_BOTON        = "#8e44ad"   # morado
K_BOTON_TXT    = "white"
K_RESULTADO    = "#c2185b"   # rosa oscuro
K_FINAL        = "#7b1fa2"   # morado
K_TEXTO_NORMAL = "#6a1b9a"
K_TEXTO_ROJO   = "#ec407a"   # rosa (antes rojo)

# ---------------------------------------------------------------
# FUNCIONES DEL ALGORITMO
# ---------------------------------------------------------------
def formato(v_arreglo):
    return "[" + ", ".join(str(v_x) for v_x in v_arreglo) + "]"


def intercambiar(v_arreglo, v_a, v_b):
    v_aux = v_arreglo[v_a]
    v_arreglo[v_a] = v_arreglo[v_b]
    v_arreglo[v_b] = v_aux


def ordenar_burbuja_con_eventos(v_numeros):
    v_arreglo = v_numeros[:]
    v_n = len(v_arreglo)
    v_pasos = []
    v_eventos = []

    v_pasos.append(("titulo", "Metodo de Ordenacion Burbuja"))
    v_pasos.append(("normal", "Ejemplo: Numeros = " + formato(v_arreglo)))
    v_pasos.append(("normal", ""))
    v_pasos.append(("rojo", "Prueba de escritorio:"))
    for v_k in range(v_n):
        v_pasos.append(("normal", f"   Numeros[{v_k}] = {v_arreglo[v_k]}"))

    for v_i in range(v_n - 1):
        v_pasos.append(("normal", ""))
        v_pasos.append(("rojo", f"Pasada {v_i + 1}: (Cuando i={v_i})  j varia 0 a {v_n - 2 - v_i}"))
        v_eventos.append({"tipo": "pasada", "arreglo": v_arreglo[:]})

        for v_j in range(v_n - 1 - v_i):
            v_comparacion = f"   j={v_j}: {v_arreglo[v_j]}>{v_arreglo[v_j + 1]}?"
            v_eventos.append({"tipo": "comparar", "i": v_j, "j": v_j + 1, "arreglo": v_arreglo[:]})
            if v_arreglo[v_j] > v_arreglo[v_j + 1]:
                intercambiar(v_arreglo, v_j, v_j + 1)
                v_pasos.append(("normal", f"{v_comparacion} Si, intercambio  <->  {formato(v_arreglo)}"))
                v_eventos.append({"tipo": "intercambio", "i": v_j, "j": v_j + 1, "arreglo": v_arreglo[:]})
            else:
                v_pasos.append(("normal", f"{v_comparacion} No"))

        v_pasos.append(("resultado", f"   Resultado: {formato(v_arreglo)}"))

    v_pasos.append(("normal", ""))
    v_pasos.append(("final", f"Resultado final: {formato(v_arreglo)}"))
    v_eventos.append({"tipo": "fin", "arreglo": v_arreglo[:]})
    return v_arreglo, v_pasos, v_eventos


def leer_numeros(v_texto):
    v_partes = v_texto.replace(",", " ").split()
    if len(v_partes) < 2:
        raise ValueError("Ingresa al menos 2 numeros.")
    return [int(v_p) for v_p in v_partes]


# ---------------------------------------------------------------
# INTERFAZ
# ---------------------------------------------------------------
def mostrar_pasos(v_salida, v_pasos):
    v_salida.config(state="normal")
    v_salida.delete("1.0", tk.END)
    for v_etiqueta, v_texto in v_pasos:
        v_salida.insert(tk.END, v_texto + "\n", v_etiqueta)
    v_salida.config(state="disabled")


class AnimadorBarras:
    def __init__(self, v_canvas):
        self.canvas = v_canvas
        self.arreglo = []
        self.barras = []
        self.animando = False

    def dibujar(self, v_arreglo, resaltar=None, intercambio=None):
        self.canvas.delete("all")
        self.arreglo = v_arreglo[:]
        self.barras = []
        v_ancho_total = int(self.canvas.winfo_width()) or 640
        v_alto_total = int(self.canvas.winfo_height()) or 260
        v_margen = 20
        if not v_arreglo:
            return
        v_max_val = max(v_arreglo) or 1
        v_n = len(v_arreglo)
        v_espacio = (v_ancho_total - 2 * v_margen) / v_n
        v_ancho_barra = min(v_espacio * 0.7, 70)

        for v_idx, v_valor in enumerate(v_arreglo):
            v_alto = (v_valor / v_max_val) * (v_alto_total - 60)
            v_x0 = v_margen + v_idx * v_espacio + (v_espacio - v_ancho_barra) / 2
            v_x1 = v_x0 + v_ancho_barra
            v_y1 = v_alto_total - 30
            v_y0 = v_y1 - v_alto

            v_color = K_BARRA_NORMAL
            if resaltar and v_idx in resaltar:
                v_color = K_BARRA_COMP
            if intercambio and v_idx in intercambio:
                v_color = K_BARRA_INTER

            v_rect = self.canvas.create_rectangle(v_x0, v_y0, v_x1, v_y1, fill=v_color, outline="")
            v_texto = self.canvas.create_text((v_x0 + v_x1) / 2, v_y0 - 12,
                                            text=str(v_valor),
                                            font=("Segoe UI", 10, "bold"),
                                            fill=K_TEXTO_NORMAL)
            self.barras.append((v_rect, v_texto))

    def animar_eventos(self, v_eventos, v_al_terminar=None):
        self.animando = True
        v_indice = [0]

        def paso():
            if v_indice[0] >= len(v_eventos):
                self.animando = False
                if v_al_terminar:
                    v_al_terminar()
                return
            v_ev = v_eventos[v_indice[0]]
            v_indice[0] += 1

            if v_ev["tipo"] == "comparar":
                self.dibujar(v_ev["arreglo"], resaltar=(v_ev["i"], v_ev["j"]))
                v_delay = 300
            elif v_ev["tipo"] == "intercambio":
                self.dibujar(v_ev["arreglo"], intercambio=(v_ev["i"], v_ev["j"]))
                v_delay = 500
            elif v_ev["tipo"] == "pasada":
                self.dibujar(v_ev["arreglo"])
                v_delay = 250
            else:
                self.dibujar(v_ev["arreglo"])
                v_delay = 300

            self.canvas.after(v_delay, paso)

        paso()


# ---------------------------------------------------------------
# ACCIONES
# ---------------------------------------------------------------
def accion_ordenar(v_entrada, v_salida, v_lbl_resultado, v_animador):
    try:
        v_numeros = leer_numeros(v_entrada.get())
    except ValueError as error:
        messagebox.showerror("Dato invalido", f"Revisa los numeros ingresados.\n{error}")
        return
    if v_animador.animando:
        return
    v_ordenado, v_pasos, v_eventos = ordenar_burbuja_con_eventos(v_numeros)
    mostrar_pasos(v_salida, v_pasos)
    v_lbl_resultado.config(text="Ordenado: " + formato(v_ordenado))
    v_animador.dibujar(v_numeros)
    v_animador.animar_eventos(v_eventos)


def accion_limpiar(v_entrada, v_salida, v_lbl_resultado, v_animador):
    v_entrada.delete(0, tk.END)
    v_entrada.insert(0, K_NUMEROS_INICIALES)
    v_salida.config(state="normal")
    v_salida.delete("1.0", tk.END)
    v_salida.config(state="disabled")
    v_lbl_resultado.config(text="")
    try:
        v_animador.dibujar(leer_numeros(K_NUMEROS_INICIALES))
    except Exception:
        v_animador.canvas.delete("all")


def crear_interfaz():
    v_ventana = tk.Tk()
    v_ventana.title("Metodo de Ordenacion Burbuja")
    v_ventana.geometry("720x820")
    v_ventana.configure(bg=K_FONDO)

    tk.Label(v_ventana, text="Metodo de Ordenacion Burbuja",
             font=("Segoe UI", 18, "bold"), fg=K_TITULO, bg=K_FONDO).pack(pady=(15, 5))

    v_marco = tk.Frame(v_ventana, bg=K_FONDO)
    v_marco.pack(pady=5)
    tk.Label(v_marco, text="Numeros (separados por espacio):",
             font=("Segoe UI", 11), fg=K_TITULO, bg=K_FONDO).grid(row=0, column=0, padx=5)
    v_entrada = tk.Entry(v_marco, font=("Segoe UI", 12), width=28, justify="center",
                       fg=K_TITULO, highlightbackground="#ce93d8", highlightcolor=K_BARRA_INTER)
    v_entrada.insert(0, K_NUMEROS_INICIALES)
    v_entrada.grid(row=0, column=1, padx=5)

    v_marco_botones = tk.Frame(v_ventana, bg=K_FONDO)
    v_marco_botones.pack(pady=8)

    v_lbl_resultado = tk.Label(v_ventana, text="", font=("Segoe UI", 13, "bold"),
                             fg=K_RESULTADO, bg=K_FONDO)

    # Canvas de barras
    v_marco_barras = tk.Frame(v_ventana, bg="white", bd=1, relief="solid")
    v_marco_barras.pack(fill="x", padx=15, pady=(5, 10))
    v_canvas = tk.Canvas(v_marco_barras, bg="white", height=260, highlightthickness=0)
    v_canvas.pack(fill="both", expand=True)
    v_animador = AnimadorBarras(v_canvas)

    # Cuadro de texto
    v_marco_texto = tk.Frame(v_ventana)
    v_marco_texto.pack(fill="both", expand=True, padx=15, pady=5)
    v_barra = tk.Scrollbar(v_marco_texto)
    v_barra.pack(side="right", fill="y")
    v_salida = tk.Text(v_marco_texto, font=("Consolas", 11), bg="white",
                     yscrollcommand=v_barra.set, state="disabled", wrap="none")
    v_salida.pack(side="left", fill="both", expand=True)
    v_barra.config(command=v_salida.yview)

    v_salida.tag_config("titulo", foreground=K_TITULO,      font=("Consolas", 13, "bold"))
    v_salida.tag_config("rojo",   foreground=K_TEXTO_ROJO,  font=("Consolas", 11, "bold"))
    v_salida.tag_config("normal", foreground=K_TEXTO_NORMAL)
    v_salida.tag_config("resultado", foreground="#4a148c", font=("Consolas", 11, "bold"))
    v_salida.tag_config("final",  foreground=K_FINAL,       font=("Consolas", 12, "bold"))

    tk.Button(v_marco_botones, text="Ordenar", font=("Segoe UI", 11, "bold"),
              bg=K_BOTON, fg=K_BOTON_TXT, activebackground=K_BARRA_INTER,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_ordenar(v_entrada, v_salida, v_lbl_resultado, v_animador)).pack(side="left", padx=6)
    tk.Button(v_marco_botones, text="Limpiar", font=("Segoe UI", 11),
              bg="#ce93d8", fg=K_TITULO, activebackground=K_BARRA_COMP,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_limpiar(v_entrada, v_salida, v_lbl_resultado, v_animador)).pack(side="left", padx=6)

    v_lbl_resultado.pack(pady=8)

    v_ventana.update_idletasks()
    try:
        v_animador.dibujar(leer_numeros(K_NUMEROS_INICIALES))
    except Exception:
        pass

    return v_ventana


def main():
    v_ventana = crear_interfaz()
    v_ventana.mainloop()


if __name__ == "__main__":
    main()
