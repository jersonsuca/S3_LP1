import tkinter as tk

class VisualizadorInsercion:
    def __init__(self, v_raiz):
        self.raiz = v_raiz
        self.raiz.title("Ordenamiento por Insercion")
        self.raiz.geometry("600x560")
        self.raiz.configure(bg="#fcf5f7")
        
        # Datos iniciales basados en tu codigo de C++
        self.arr = [64, 25, 12, 22, 11]
        self.n = len(self.arr)
        
        # Generar los pasos para la prueba de escritorio
        self.pasos = []
        self.generar_pasos()
        self.indice_paso = 0
        
        # Canvas para representar las barras verticales
        self.canvas = tk.Canvas(v_raiz, width=520, height=200, bg="#ffffff", highlightthickness=1, highlightbackground="#e0c2cb")
        self.canvas.pack(pady=15)
        
        # Area de texto para la prueba de escritorio abajo
        self.texto_log = tk.Text(v_raiz, height=12, width=70, bg="#ffffff", fg="#4a3b40", font=("Consolas", 9))
        self.texto_log.pack(pady=5)
        
        # Boton para avanzar en el ordenamiento
        self.boton = tk.Button(v_raiz, text="Siguiente Paso", command=self.siguiente_paso, bg="#d87093", fg="#ffffff", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=5)
        self.boton.pack(pady=10)
        
        # Mostrar el estado inicial
        self.actualizar_vista()

    def generar_pasos(self):
        v_arr = list(self.arr)
        self.pasos.append({
            "array": list(v_arr),
            "mensaje": f"Array inicial: {v_arr}"
        })
        for v_i in range(1, self.n):
            v_key = v_arr[v_i]
            v_j = v_i - 1
            self.pasos.append({
                "array": list(v_arr),
                "mensaje": f"Pasada {v_i} (key = {v_key}):"
            })
            while v_j >= 0 and v_arr[v_j] > v_key:
                self.pasos.append({
                    "array": list(v_arr),
                    "mensaje": f"  {v_arr[v_j]} > {v_key} -> Desplaza {v_arr[v_j]} a la derecha"
                })
                v_arr[v_j + 1] = v_arr[v_j]
                v_j = v_j - 1
            v_arr[v_j + 1] = v_key
            self.pasos.append({
                "array": list(v_arr),
                "mensaje": f"  Estado actual: {v_arr}\n"
            })
        self.pasos.append({
            "array": list(v_arr),
            "mensaje": f"Array final ordenado: {v_arr}"
        })

    def actualizar_vista(self):
        if self.indice_paso < len(self.pasos):
            v_paso = self.pasos[self.indice_paso]
            self.dibujar_barras(v_paso["array"])
            self.texto_log.insert(tk.END, v_paso["mensaje"] + "\n")
            self.texto_log.see(tk.END)
            self.indice_paso += 1
        else:
            self.boton.config(state=tk.DISABLED, text="Ordenamiento Finalizado")

    def siguiente_paso(self):
        self.actualizar_vista()

    def dibujar_barras(self, v_arreglo_actual):
        self.canvas.delete("all")
        v_max_val = max(self.arr)
        v_ancho_canvas = 520
        v_n = len(v_arreglo_actual)
        v_ancho_barra = v_ancho_canvas // v_n - 15
        
        for v_idx, v_val in enumerate(v_arreglo_actual):
            v_x0 = v_idx * (v_ancho_barra + 15) + 25
            v_y0 = 180 - (v_val / v_max_val) * 130
            v_x1 = v_x0 + v_ancho_barra
            v_y1 = 180
            
            # Dibujar barra vertical
            self.canvas.create_rectangle(v_x0, v_y0, v_x1, v_y1, fill="#d87093", outline="#c71585")
            # Mostrar el valor numerico encima de la barra
            self.canvas.create_text(v_x0 + v_ancho_barra / 2, v_y0 - 10, text=str(v_val), font=("Arial", 10, "bold"), fill="#555555")

if __name__ == "__main__":
    v_raiz = tk.Tk()
    v_app = VisualizadorInsercion(v_raiz)
    v_raiz.mainloop()
