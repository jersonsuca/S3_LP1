import tkinter as tk
from tkinter import messagebox


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_secuencial(v_arreglo, v_buscar):
  v_resultados_texto = ""
  v_encontrado = 0
  v_n = len(v_arreglo)

  # Cabecera y línea divisoria exacta
  v_resultados_texto += f"{'iteracion':<12} {'i':<6} {'arreglo[i]'}\n"
  v_resultados_texto += "--------------------------------------------------\n"

  for v_i in range(v_n):
    v_iteracion = v_i + 1

    if v_arreglo[v_i] == v_buscar:
      v_resultados_texto += (
          f"{v_iteracion:<12} {v_i:<6} {v_arreglo[v_i]:<12}    Si\n"
      )
      v_resultados_texto += "\nElemento encontrado:\n"
      v_resultados_texto += f"indice: {v_i}\n"
      v_resultados_texto += f"iteracion: {v_iteracion}\n"
      v_resultados_texto += f"contenido: {v_arreglo[v_i]}\n"
      v_encontrado = 1
      break
    else:
      v_resultados_texto += (
          f"{v_iteracion:<12} {v_i:<6} {v_arreglo[v_i]:<12}    No\n"
      )

  if v_encontrado == 0:
    v_resultados_texto += (
        f"\nEl numero {v_buscar} no se encuentra en el arreglo.\n"
    )

  return v_resultados_texto


# --- FUNCIÓN DE CONTROL DE LA INTERFAZ ---
def ejecutar():
  try:
    v_texto_arreglo = v_entrada_arreglo.get()
    if "," in v_texto_arreglo:
      v_arreglo = [int(v_x.strip()) for v_x in v_texto_arreglo.split(",") if v_x.strip()]
    else:
      v_arreglo = [int(v_x) for v_x in v_texto_arreglo.split() if v_x.strip()]

    if not v_arreglo:
      messagebox.showerror("Error", "El arreglo no puede estar vacio.")
      return

    v_buscar = int(v_entrada_buscar.get())
  except ValueError:
    messagebox.showerror(
        "Error", "Por favor, ingrese unicamente numeros enteros validos."
    )
    return

  v_txt_resultado.config(state=tk.NORMAL)
  v_txt_resultado.delete("1.0", tk.END)

  v_txt_resultado.insert(tk.END, f"Arreglo ingresado: {v_arreglo}\n")
  v_txt_resultado.insert(tk.END, f"Buscar: {v_buscar}\n\n")

  v_salida_tabla = buscar_secuencial(v_arreglo, v_buscar)
  v_txt_resultado.insert(tk.END, v_salida_tabla)

  v_txt_resultado.config(state=tk.DISABLED)


# --- CONFIGURACIÓN DE LA VENTANA (Estética Pastel Femenina) ---
v_root = tk.Tk()
v_root.title("Busqueda Secuencial - Prueba de Escritorio")
v_root.geometry("580x620")
v_root.config(bg="#FFF0F5")  # Fondo rosa pastel muy suave

# Título principal
v_lbl_titulo = tk.Label(
    v_root,
    text="Busqueda Secuencial",
    font=("Segoe UI", 16, "bold"),
    bg="#FFF0F5",
    fg="#8A2BE2",  # Lila elegante
)
v_lbl_titulo.pack(pady=12)

# Contenedor de entradas
v_frame_inputs = tk.Frame(
    v_root, bg="#FFE4E1", padx=15, pady=15, relief="groove", bd=2
)
v_frame_inputs.pack(pady=5, padx=20, fill="x")

v_lbl_arreglo = tk.Label(
    v_frame_inputs,
    text="Elementos del arreglo (ej: 64, 25, 12, 22, 11):",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
v_lbl_arreglo.grid(row=0, column=0, sticky="w", pady=3)

v_entrada_arreglo = tk.Entry(
    v_frame_inputs, width=32, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
v_entrada_arreglo.grid(row=1, column=0, pady=5, sticky="w")
v_entrada_arreglo.insert(0, "64, 25, 12, 22, 11")

v_lbl_buscar = tk.Label(
    v_frame_inputs,
    text="Numero que va a buscar:",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
v_lbl_buscar.grid(row=2, column=0, sticky="w", pady=(8, 3))

v_entrada_buscar = tk.Entry(
    v_frame_inputs, width=12, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
v_entrada_buscar.grid(row=3, column=0, sticky="w", pady=5)
v_entrada_buscar.insert(0, "22")

# Botón estilizado
v_btn_ejecutar = tk.Button(
    v_root,
    text="Ejecutar Busqueda",
    command=ejecutar,
    bg="#D8BFD8",  # Lila pastel
    fg="#4B0082",
    font=("Segoe UI", 11, "bold"),
    activebackground="#FFB6C1",
    relief="raised",
    padx=12,
    pady=6,
)
v_btn_ejecutar.pack(pady=12)

# Cuadro de resultados
v_txt_resultado = tk.Text(
    v_root,
    height=18,
    width=65,
    font=("Consolas", 10),
    bg="#FFFFFF",
    fg="#333333",
    state=tk.DISABLED,
)
v_txt_resultado.pack(pady=10, padx=20)

v_root.mainloop()
