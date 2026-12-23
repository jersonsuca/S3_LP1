import tkinter as tk
from tkinter import ttk, messagebox

# ---------- Colores ----------
K_COLOR_NORMAL = "#B0BEC5"     # gris: fuera del subgrupo actual
K_COLOR_GRUPO = "#64B5F6"      # azul: elementos del subgrupo (separados por gap)
K_COLOR_TOMAR = "#FFD54F"      # amarillo: elemento i que se toma (temp)
K_COLOR_COMPARA = "#EF5350"    # rojo: elemento arr[j-gap] que se compara
K_COLOR_HUECO = "#FFA726"      # naranja: posición j (hueco)
K_COLOR_DESPLAZA = "#AB47BC"   # morado: elemento desplazado
K_COLOR_INSERTA = "#66BB6A"    # verde: temp insertado / ordenado


# ---------- Lógica: genera todos los pasos del algoritmo ----------
def generar_pasos(v_datos):
    v_arr = v_datos[:]
    v_n = len(v_arr)
    v_pasos = []

    def agregar(v_msg, v_kind="info", gap=None, v_i=None, v_j=None, v_temp=None, v_comp=()):
        v_pasos.append({
            "arr": v_arr[:], "msg": v_msg, "kind": v_kind,
            "gap": gap, "i": v_i, "j": v_j, "temp": v_temp, "comp": v_comp,
        })

    agregar("Arreglo original: " + " ".join(map(str, v_arr)))

    gap = v_n // 2
    while gap > 0:
        agregar(f"=== Nuevo incremento: gap = {gap} ===", gap=gap)

        for v_i in range(gap, v_n):
            v_temp = v_arr[v_i]
            v_j = v_i
            agregar(f"i = {v_i}: se guarda temp = arr[{v_i}] = {v_temp}",
                    "tomar", gap, v_i, v_j, v_temp)

            while v_j >= gap:
                agregar(f"Comparar arr[{v_j - gap}] = {v_arr[v_j - gap]} con temp = {v_temp}",
                        "comparar", gap, v_i, v_j, v_temp, (v_j - gap, v_j))
                if v_arr[v_j - gap] > v_temp:
                    v_valor = v_arr[v_j - gap]
                    v_arr[v_j] = v_valor
                    agregar(f"{v_valor} > {v_temp}: se desplaza {v_valor} de la posición "
                            f"{v_j - gap} a la {v_j}",
                            "desplazar", gap, v_i, v_j, v_temp, (v_j - gap, v_j))
                    v_j -= gap
                else:
                    agregar(f"{v_arr[v_j - gap]} no es mayor que {v_temp}: se detiene",
                            "detener", gap, v_i, v_j, v_temp, (v_j - gap, v_j))
                    break

            v_arr[v_j] = v_temp
            agregar(f"Se inserta temp = {v_temp} en la posición {v_j}",
                    "insertar", gap, v_i, v_j, v_temp, (v_j,))

        gap //= 2

    agregar("¡Arreglo ordenado! " + " ".join(map(str, v_arr)), "fin")
    return v_pasos


# ---------- Interfaz ----------
class AppShell:
    ANCHO, ALTO = 800, 380

    def __init__(self, v_root):
        self.root = v_root
        v_root.title("Ordenación Shell - paso a paso")
        v_root.resizable(False, False)

        self.pasos = []
        self.indice = 0
        self.auto = False
        self.after_id = None

        # Entrada de datos
        v_top = ttk.Frame(v_root, padding=8)
        v_top.pack(fill="x")
        ttk.Label(v_top, text="Datos (separados por espacio):").pack(side="left")
        self.entrada = ttk.Entry(v_top, width=30)
        self.entrada.insert(0, "64 25 12 22 11")
        self.entrada.pack(side="left", padx=6)
        ttk.Button(v_top, text="Cargar", command=self.cargar).pack(side="left")

        # Canvas
        self.canvas = tk.Canvas(v_root, width=self.ANCHO, height=self.ALTO,
                                bg="white", highlightthickness=1,
                                highlightbackground="#999")
        self.canvas.pack(padx=8)

        # Información del paso
        self.lbl_info = ttk.Label(v_root, text="", font=("Segoe UI", 11, "bold"),
                                  wraplength=780)
        self.lbl_info.pack(pady=(6, 0))
        self.lbl_vars = ttk.Label(v_root, text="", font=("Consolas", 10))
        self.lbl_vars.pack()
        self.lbl_paso = ttk.Label(v_root, text="")
        self.lbl_paso.pack()

        # Botones
        v_bar = ttk.Frame(v_root, padding=6)
        v_bar.pack()
        ttk.Button(v_bar, text="⏮ Reiniciar", command=self.reiniciar).grid(row=0, column=0, padx=3)
        ttk.Button(v_bar, text="◀ Anterior", command=self.anterior).grid(row=0, column=1, padx=3)
        ttk.Button(v_bar, text="Siguiente ▶", command=self.siguiente).grid(row=0, column=2, padx=3)
        self.btn_auto = ttk.Button(v_bar, text="▶ Reproducir", command=self.alternar_auto)
        self.btn_auto.grid(row=0, column=3, padx=3)
        ttk.Label(v_bar, text="Velocidad:").grid(row=0, column=4, padx=(12, 2))
        self.velocidad = tk.Scale(v_bar, from_=200, to=2000, orient="horizontal",
                                  length=120, showvalue=False)
        self.velocidad.set(900)
        self.velocidad.grid(row=0, column=5)
        ttk.Label(v_bar, text="(ms)").grid(row=0, column=6)

        # Registro de pasos
        v_frame_log = ttk.Frame(v_root, padding=(8, 0, 8, 8))
        v_frame_log.pack(fill="both")
        self.log = tk.Listbox(v_frame_log, height=6, font=("Consolas", 9))
        v_sb = ttk.Scrollbar(v_frame_log, command=self.log.yview)
        self.log.config(yscrollcommand=v_sb.set)
        self.log.pack(side="left", fill="both", expand=True)
        v_sb.pack(side="right", fill="y")

        # Leyenda
        v_leyenda = ttk.Frame(v_root, padding=(8, 0, 8, 8))
        v_leyenda.pack()
        for v_color, v_txt in [(K_COLOR_GRUPO, "Subgrupo"), (K_COLOR_TOMAR, "temp (i)"),
                           (K_COLOR_COMPARA, "Comparado"), (K_COLOR_HUECO, "Posición j"),
                           (K_COLOR_DESPLAZA, "Desplazado"), (K_COLOR_INSERTA, "Insertado")]:
            tk.Label(v_leyenda, bg=v_color, width=2).pack(side="left", padx=(6, 2))
            ttk.Label(v_leyenda, text=v_txt).pack(side="left")

        self.cargar()

    # ----- Control -----
    def cargar(self):
        try:
            v_datos = [int(v_x) for v_x in self.entrada.get().split()]
            if len(v_datos) < 2:
                raise ValueError
            if any(v_d < 0 for v_d in v_datos):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingresa al menos 2 números enteros "
                                          "positivos separados por espacios.")
            return
        self.detener_auto()
        self.pasos = generar_pasos(v_datos)
        self.indice = 0
        self.log.delete(0, "end")
        self.mostrar()

    def reiniciar(self):
        self.detener_auto()
        self.indice = 0
        self.mostrar()

    def siguiente(self):
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
        else:
            self.detener_auto()

    def anterior(self):
        if self.indice > 0:
            self.indice -= 1
            self.mostrar()

    def alternar_auto(self):
        if self.auto:
            self.detener_auto()
        else:
            if self.indice >= len(self.pasos) - 1:
                self.indice = 0
            self.auto = True
            self.btn_auto.config(text="⏸ Pausar")
            self.ciclo_auto()

    def ciclo_auto(self):
        if not self.auto:
            return
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
            self.after_id = self.root.after(self.velocidad.get(), self.ciclo_auto)
        else:
            self.detener_auto()

    def detener_auto(self):
        self.auto = False
        self.btn_auto.config(text="▶ Reproducir")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    # ----- Dibujo -----
    def mostrar(self):
        v_p = self.pasos[self.indice]
        self.dibujar(v_p)

        self.lbl_info.config(text=v_p["msg"])
        gap = v_p["gap"] if v_p["gap"] is not None else "-"
        v_i = v_p["i"] if v_p["i"] is not None else "-"
        v_j = v_p["j"] if v_p["j"] is not None else "-"
        v_temp = v_p["temp"] if v_p["temp"] is not None else "-"
        self.lbl_vars.config(text=f"gap = {gap}   i = {v_i}   j = {v_j}   temp = {v_temp}")
        self.lbl_paso.config(text=f"Paso {self.indice} de {len(self.pasos) - 1}")

        # Registro acumulado hasta el paso actual
        self.log.delete(0, "end")
        for v_k in range(self.indice + 1):
            self.log.insert("end", f"{v_k:>3}. {self.pasos[v_k]['msg']}")
        self.log.see("end")

    def color_barra(self, v_idx, v_p):
        v_kind, gap, v_i, v_j, v_comp = v_p["kind"], v_p["gap"], v_p["i"], v_p["j"], v_p["comp"]

        if v_kind == "fin":
            return K_COLOR_INSERTA
        if gap is None:
            return K_COLOR_NORMAL

        v_color = K_COLOR_NORMAL
        # Subgrupo del incremento actual (mismo residuo que i)
        if v_i is not None and v_idx % gap == v_i % gap:
            v_color = K_COLOR_GRUPO

        if v_kind == "tomar" and v_idx == v_i:
            v_color = K_COLOR_TOMAR
        elif v_kind == "comparar":
            if v_idx == v_comp[0]:
                v_color = K_COLOR_COMPARA
            elif v_idx == v_comp[1]:
                v_color = K_COLOR_HUECO
        elif v_kind == "desplazar":
            if v_idx == v_comp[1]:
                v_color = K_COLOR_DESPLAZA
            elif v_idx == v_comp[0]:
                v_color = K_COLOR_HUECO
        elif v_kind == "detener":
            if v_idx == v_comp[0]:
                v_color = K_COLOR_COMPARA
            elif v_idx == v_comp[1]:
                v_color = K_COLOR_HUECO
        elif v_kind == "insertar" and v_idx == v_comp[0]:
            v_color = K_COLOR_INSERTA
        return v_color

    def dibujar(self, v_p):
        v_c = self.canvas
        v_c.delete("all")
        v_arr = v_p["arr"]
        v_n = len(v_arr)
        v_maximo = max(max(v_arr), 1)

        v_margen_izq, v_margen_der = 30, 150       # espacio a la derecha para temp
        v_base_y = self.ALTO - 40
        v_alto_max = self.ALTO - 110
        v_area = self.ANCHO - v_margen_izq - v_margen_der
        v_ancho_slot = v_area / v_n
        v_ancho_barra = min(v_ancho_slot * 0.7, 90)

        # Línea base
        v_c.create_line(v_margen_izq - 10, v_base_y, v_margen_izq + v_area, v_base_y, fill="#555")

        for v_idx, v_val in enumerate(v_arr):
            v_x_centro = v_margen_izq + v_ancho_slot * v_idx + v_ancho_slot / 2
            v_x1, v_x2 = v_x_centro - v_ancho_barra / 2, v_x_centro + v_ancho_barra / 2
            v_h = max(10, (v_val / v_maximo) * v_alto_max)
            v_y1 = v_base_y - v_h
            v_c.create_rectangle(v_x1, v_y1, v_x2, v_base_y,
                               fill=self.color_barra(v_idx, v_p), outline="#37474F", width=2)
            v_c.create_text(v_x_centro, v_y1 - 12, text=str(v_val), font=("Segoe UI", 12, "bold"))
            v_c.create_text(v_x_centro, v_base_y + 16, text=f"[{v_idx}]", font=("Consolas", 10))

        # Flechas / marcas de i y j
        if v_p["i"] is not None and v_p["kind"] != "fin":
            self.marca(v_p["i"], "i", "#F9A825", v_margen_izq, v_ancho_slot, v_base_y + 32)
        if v_p["j"] is not None and v_p["kind"] in ("comparar", "desplazar", "detener", "insertar"):
            v_pos = v_p["comp"][0] if v_p["kind"] == "insertar" else v_p["j"]
            self.marca(v_pos, "j", "#EF6C00", v_margen_izq, v_ancho_slot, v_base_y + 32, desplazar=14)

        # Recuadro de temp
        if v_p["temp"] is not None and v_p["kind"] != "fin":
            v_tx = v_margen_izq + v_area + 40
            v_ht = max(10, (v_p["temp"] / v_maximo) * v_alto_max)
            v_c.create_text(v_tx + 35, 25, text="temp", font=("Segoe UI", 11, "bold"))
            v_c.create_rectangle(v_tx, v_base_y - v_ht, v_tx + 70, v_base_y,
                               fill=K_COLOR_TOMAR, outline="#37474F", width=2, dash=(4, 2))
            v_c.create_text(v_tx + 35, v_base_y - v_ht - 12, text=str(v_p["temp"]),
                          font=("Segoe UI", 12, "bold"))

        # Título del gap
        if v_p["gap"] is not None:
            v_c.create_text(10, 12, anchor="w", text=f"Incremento (gap) = {v_p['gap']}",
                          font=("Segoe UI", 12, "bold"), fill="#1565C0")

    def marca(self, v_idx, v_texto, v_color, v_margen_izq, v_ancho_slot, v_y, desplazar=0):
        v_x = v_margen_izq + v_ancho_slot * v_idx + v_ancho_slot / 2 + desplazar
        self.canvas.create_text(v_x, v_y, text=f"▲{v_texto}", fill=v_color,
                                font=("Segoe UI", 10, "bold"))


if __name__ == "__main__":
    v_root = tk.Tk()
    AppShell(v_root)
    v_root.mainloop()
