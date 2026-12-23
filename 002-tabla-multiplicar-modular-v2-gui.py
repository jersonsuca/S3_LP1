import tkinter as tk
from tkinter import messagebox

def mostrar_tabla():
    # Obtener el número ingresado
    v_entrada = v_campo_numero.get().strip()
    
    # Validar que sea un entero
    try:
        v_n = int(v_entrada)
    except ValueError:
        messagebox.showerror("Error", "Debes ingresar un número entero válido.")
        return
    
    # Limpiar el área de resultados
    v_texto_resultado.config(state="normal")
    v_texto_resultado.delete("1.0", tk.END)
    
    # Generar la tabla
    v_texto_resultado.insert(tk.END, f"Tabla de multiplicar del {v_n}:\n")
    v_texto_resultado.insert(tk.END, "-" * 25 + "\n")
    for v_i in range(1, 11):
        v_texto_resultado.insert(tk.END, f"{v_n} x {v_i:2} = {v_n * v_i}\n")
    
    v_texto_resultado.config(state="disabled")

def limpiar():
    v_campo_numero.delete(0, tk.END)
    v_texto_resultado.config(state="normal")
    v_texto_resultado.delete("1.0", tk.END)
    v_texto_resultado.config(state="disabled")
    v_campo_numero.focus()

# --- Ventana principal ---
v_ventana = tk.Tk()
v_ventana.title("Tabla de Multiplicar")
v_ventana.geometry("400x450")
v_ventana.resizable(False, False)

# --- Título ---
v_titulo = tk.Label(v_ventana, text="Tabla de Multiplicar", 
                  font=("Arial", 16, "bold"))
v_titulo.pack(pady=10)

# --- Marco para entrada ---
v_marco_entrada = tk.Frame(v_ventana)
v_marco_entrada.pack(pady=5)

tk.Label(v_marco_entrada, text="Número entero:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)

v_campo_numero = tk.Entry(v_marco_entrada, font=("Arial", 12), width=10, justify="center")
v_campo_numero.pack(side=tk.LEFT, padx=5)
v_campo_numero.focus()

# Permitir presionar Enter para calcular
v_campo_numero.bind("<Return>", lambda v_event: mostrar_tabla())

# --- Botones ---
v_marco_botones = tk.Frame(v_ventana)
v_marco_botones.pack(pady=10)

v_btn_calcular = tk.Button(v_marco_botones, text="Mostrar tabla", 
                         command=mostrar_tabla, 
                         font=("Arial", 11), bg="#4CAF50", fg="white", width=14)
v_btn_calcular.pack(side=tk.LEFT, padx=5)

v_btn_limpiar = tk.Button(v_marco_botones, text="Limpiar", 
                        command=limpiar,
                        font=("Arial", 11), bg="#f44336", fg="white", width=10)
v_btn_limpiar.pack(side=tk.LEFT, padx=5)

# --- Área de resultados ---
v_texto_resultado = tk.Text(v_ventana, font=("Courier", 11), width=32, height=13, 
                          state="disabled", bg="#f5f5f5")
v_texto_resultado.pack(pady=10, padx=20)

# --- Iniciar ---
v_ventana.mainloop()
