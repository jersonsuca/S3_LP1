import tkinter as tk
from tkinter import messagebox, scrolledtext

def mostrar_array(v_arr):
    return "[" + ", ".join(map(str, v_arr)) + "]"

def ejecutar_burbuja(v_arr_original, v_texto_salida):
    v_arr = list(v_arr_original)
    v_n = len(v_arr)
    
    v_texto_salida.insert(tk.END, f"Números almacenados en un array = {mostrar_array(v_arr)}\n\n")
    v_texto_salida.insert(tk.END, "Prueba de escritorio\n\n")
    
    v_indices_str = ", ".join([f"números [{v_i}] = {v_arr[v_i]}" for v_i in range(v_n)])
    v_texto_salida.insert(tk.END, f"Índices : {v_indices_str}\n\n")
    
    for v_i in range(v_n - 1):
        v_texto_salida.insert(tk.END, f"Pasada {v_i + 1} (i = {v_i}), j varía de 0 a {v_n - 2 - v_i}:\n\n")
        
        for v_j in range(v_n - 1 - v_i):
            v_texto_salida.insert(tk.END, f"  j = {v_j}: {v_arr[v_j]} > {v_arr[v_j + 1]}? ")
            if v_arr[v_j] > v_arr[v_j + 1]:
                v_texto_salida.insert(tk.END, "Sí. Intercambio -> ")
                v_arr[v_j], v_arr[v_j + 1] = v_arr[v_j + 1], v_arr[v_j]
                v_texto_salida.insert(tk.END, f"{mostrar_array(v_arr)}\n\n")
            else:
                v_texto_salida.insert(tk.END, "No.\n\n")
                
        v_texto_salida.insert(tk.END, f"Resultado: {mostrar_array(v_arr)}\n\n")
        
    v_texto_salida.insert(tk.END, f"Resultado final: {mostrar_array(v_arr)}\n")

def iniciar_ordenamiento(v_entry_numeros, v_texto_salida):
    v_texto_salida.delete(1.0, tk.END)
    v_entrada = v_entry_numeros.get().strip()
    if not v_entrada:
        v_arr = [64, 25, 12, 22, 11]
    else:
        try:
            v_arr = [int(v_x.strip()) for v_x in v_entrada.split(",")]
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa solo números enteros separados por comas.")
            return
            
    ejecutar_burbuja(v_arr, v_texto_salida)

def crear_interfaz():
    v_ventana = tk.Tk()
    v_ventana.title("Simulador de Ordenamiento Burbuja")
    v_ventana.geometry("750x600")  # Corregido de comas a 'x'
    
    # Paleta de colores femenina y delicada (tonos pasteles, rosados y cremas)
    K_COLOR_FONDO = "#fdf6f9"
    K_COLOR_CONTENEDOR = "#ffffff"
    K_COLOR_BOTON = "#e8a4a4"
    K_COLOR_BOTON_HOVER = "#f4c2c2"
    K_COLOR_TEXTO = "#4a3b4c"
    
    v_ventana.config(bg=K_COLOR_FONDO)
    
    # Título principal
    v_titulo = tk.Label(v_ventana, text="Ordenamiento Burbuja - Prueba de Escritorio", 
                      font=("Helvetica", 13, "bold"), bg=K_COLOR_FONDO, fg=K_COLOR_TEXTO)
    v_titulo.pack(pady=15)
    
    # Contenedor de entrada
    v_frame_input = tk.Frame(v_ventana, bg=K_COLOR_FONDO)
    v_frame_input.pack(pady=5)
    
    v_lbl_inst = tk.Label(v_frame_input, text="Ingresa los números separados por comas:", 
                        font=("Helvetica", 10), bg=K_COLOR_FONDO, fg=K_COLOR_TEXTO)
    v_lbl_inst.pack(anchor="w", pady=2)
    
    v_entry_numeros = tk.Entry(v_frame_input, font=("Helvetica", 11), width=45, bd=2, relief="groove")
    v_entry_numeros.insert(0, "64, 25, 12, 22, 11")
    v_entry_numeros.pack(side=tk.LEFT, padx=5, pady=5)
    
    v_btn_ordenar = tk.Button(v_frame_input, text="Simular", font=("Helvetica", 10, "bold"),
                            bg=K_COLOR_BOTON, fg="white", activebackground=K_COLOR_BOTON_HOVER,
                            relief="raised", bd=2, padx=10, pady=2,
                            command=lambda: iniciar_ordenamiento(v_entry_numeros, v_area_texto))
    v_btn_ordenar.pack(side=tk.LEFT, padx=5, pady=5)
    
    # Área de texto desplazable para mostrar el paso a paso
    v_frame_texto = tk.Frame(v_ventana, bg=K_COLOR_CONTENEDOR, bd=2, relief="groove")
    v_frame_texto.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
    
    v_area_texto = scrolledtext.ScrolledText(v_frame_texto, wrap=tk.WORD, font=("Consolas", 10), 
                                         bg="#fffefd", fg="#3a2e3b", bd=0)
    v_area_texto.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
    
    v_ventana.mainloop()

if __name__ == "__main__":
    crear_interfaz()
