import tkinter as tk
from tkinter import messagebox

# --- Variables globales ---
v_primer_numero = None
v_operacion = None
v_esperando_segundo = False

def agregar_digito(v_digito):
    """Agrega un dígito al display."""
    global v_esperando_segundo
    if v_esperando_segundo:
        v_display_var.set("")
        v_esperando_segundo = False
    
    v_actual = v_display_var.get()
    if v_actual == "0":
        v_display_var.set(v_digito)
    else:
        v_display_var.set(v_actual + v_digito)

def agregar_punto():
    """Agrega el punto decimal si no existe."""
    v_actual = v_display_var.get()
    if "." not in v_actual:
        v_display_var.set(v_actual + ".")

def seleccionar_operacion(v_op):
    """Guarda el primer número y la operación elegida."""
    global v_primer_numero, v_operacion, v_esperando_segundo
    
    try:
        v_primer_numero = float(v_display_var.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    v_operacion = v_op
    v_esperando_segundo = True
    v_lbl_operacion.config(text=f"{v_primer_numero} {v_op}")

def calcular():
    """Realiza la operación y muestra el resultado."""
    global v_primer_numero, v_operacion, v_esperando_segundo
    
    if v_operacion is None or v_primer_numero is None:
        return
    
    try:
        v_segundo_numero = float(v_display_var.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    try:
        if v_operacion == "+":
            v_resultado = v_primer_numero + v_segundo_numero
        elif v_operacion == "-":
            v_resultado = v_primer_numero - v_segundo_numero
        elif v_operacion == "×":
            v_resultado = v_primer_numero * v_segundo_numero
        elif v_operacion == "÷":
            if v_segundo_numero == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero")
                limpiar()
                return
            v_resultado = v_primer_numero / v_segundo_numero
        else:
            return
    except Exception as e:
        messagebox.showerror("Error", f"Error en el cálculo: {e}")
        return
    
    # Mostrar resultado (sin .0 si es entero)
    if v_resultado == int(v_resultado):
        v_display_var.set(str(int(v_resultado)))
    else:
        v_display_var.set(str(round(v_resultado, 6)))
    
    v_lbl_operacion.config(text=f"{v_primer_numero} {v_operacion} {v_segundo_numero} =")
    
    # Reiniciar para la siguiente operación
    v_primer_numero = None
    v_operacion = None
    v_esperando_segundo = False

def limpiar():
    """Reinicia todo."""
    global v_primer_numero, v_operacion, v_esperando_segundo
    v_display_var.set("0")
    v_lbl_operacion.config(text="")
    v_primer_numero = None
    v_operacion = None
    v_esperando_segundo = False

def borrar_ultimo():
    """Borra el último dígito."""
    v_actual = v_display_var.get()
    if len(v_actual) > 1:
        v_display_var.set(v_actual[:-1])
    else:
        v_display_var.set("0")

def cambiar_signo():
    """Cambia el signo del número actual."""
    v_actual = v_display_var.get()
    if v_actual and v_actual != "0":
        if v_actual.startswith("-"):
            v_display_var.set(v_actual[1:])
        else:
            v_display_var.set("-" + v_actual)

# --- Ventana principal ---
v_ventana = tk.Tk()
v_ventana.title("Calculadora")
v_ventana.geometry("340x480")
v_ventana.resizable(False, False)
v_ventana.configure(bg="#2c3e50")

# --- Variables ---
v_display_var = tk.StringVar(value="0")

# --- Display ---
v_marco_display = tk.Frame(v_ventana, bg="#2c3e50")
v_marco_display.pack(pady=15, padx=15, fill="x")

v_lbl_operacion = tk.Label(v_marco_display, text="", font=("Arial", 11), 
                          bg="#2c3e50", fg="#bdc3c7", anchor="e")
v_lbl_operacion.pack(fill="x")

v_lbl_display = tk.Label(v_marco_display, textvariable=v_display_var, 
                        font=("Arial", 28, "bold"), 
                        bg="white", fg="#2c3e50", anchor="e", 
                        padx=10, pady=10, relief="sunken", bd=2)
v_lbl_display.pack(fill="x")

# --- Marco de botones ---
v_marco_botones = tk.Frame(v_ventana, bg="#2c3e50")
v_marco_botones.pack(padx=15, pady=10, fill="both", expand=True)

# Estilos de botones
v_estilo_numero = {"font": ("Arial", 16, "bold"), "bg": "#ecf0f1", "fg": "#2c3e50",
                 "activebackground": "#bdc3c7", "relief": "raised", "bd": 1}
v_estilo_operacion = {"font": ("Arial", 16, "bold"), "bg": "#3498db", "fg": "white",
                    "activebackground": "#2980b9", "relief": "raised", "bd": 1}
v_estilo_igual = {"font": ("Arial", 16, "bold"), "bg": "#27ae60", "fg": "white",
                "activebackground": "#229954", "relief": "raised", "bd": 1}
v_estilo_limpiar = {"font": ("Arial", 16, "bold"), "bg": "#e74c3c", "fg": "white",
                  "activebackground": "#c0392b", "relief": "raised", "bd": 1}

# --- Fila 0: C, ⌫, +/-, ÷ ---
tk.Button(v_marco_botones, text="C", command=limpiar, 
          **v_estilo_limpiar).grid(row=0, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="⌫", command=borrar_ultimo, 
          **v_estilo_operacion).grid(row=0, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="+/-", command=cambiar_signo, 
          **v_estilo_operacion).grid(row=0, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="÷", command=lambda: seleccionar_operacion("÷"), 
          **v_estilo_operacion).grid(row=0, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 1: 7, 8, 9, × ---
tk.Button(v_marco_botones, text="7", command=lambda: agregar_digito("7"), 
          **v_estilo_numero).grid(row=1, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="8", command=lambda: agregar_digito("8"), 
          **v_estilo_numero).grid(row=1, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="9", command=lambda: agregar_digito("9"), 
          **v_estilo_numero).grid(row=1, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="×", command=lambda: seleccionar_operacion("×"), 
          **v_estilo_operacion).grid(row=1, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 2: 4, 5, 6, - ---
tk.Button(v_marco_botones, text="4", command=lambda: agregar_digito("4"), 
          **v_estilo_numero).grid(row=2, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="5", command=lambda: agregar_digito("5"), 
          **v_estilo_numero).grid(row=2, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="6", command=lambda: agregar_digito("6"), 
          **v_estilo_numero).grid(row=2, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="-", command=lambda: seleccionar_operacion("-"), 
          **v_estilo_operacion).grid(row=2, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 3: 1, 2, 3, + ---
tk.Button(v_marco_botones, text="1", command=lambda: agregar_digito("1"), 
          **v_estilo_numero).grid(row=3, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="2", command=lambda: agregar_digito("2"), 
          **v_estilo_numero).grid(row=3, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="3", command=lambda: agregar_digito("3"), 
          **v_estilo_numero).grid(row=3, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="+", command=lambda: seleccionar_operacion("+"), 
          **v_estilo_operacion).grid(row=3, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 4: 0, ., = ---
tk.Button(v_marco_botones, text="0", command=lambda: agregar_digito("0"), 
          **v_estilo_numero).grid(row=4, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text=".", command=agregar_punto, 
          **v_estilo_numero).grid(row=4, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(v_marco_botones, text="=", command=calcular, 
          **v_estilo_igual).grid(row=4, column=2, columnspan=2, sticky="nsew", padx=3, pady=3)

# --- Configurar grid para que se expanda ---
for v_i in range(4):
    v_marco_botones.columnconfigure(v_i, weight=1)
for v_i in range(5):
    v_marco_botones.rowconfigure(v_i, weight=1)

# --- Iniciar aplicación ---
v_ventana.mainloop()
