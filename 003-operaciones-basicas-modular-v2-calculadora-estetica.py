import tkinter as tk
from tkinter import messagebox

def agregar_numero(v_num):
    """Agrega un dígito al campo de texto enfocado actualmente."""
    v_campo_actual = v_ventana.focus_get()
    if v_campo_actual in (v_entry1, v_entry2):
        v_campo_actual.insert(tk.END, str(v_num))

def borrar_campo():
    """Limpia el campo de texto activo o ambos si ninguno está seleccionado."""
    v_campo_actual = v_ventana.focus_get()
    if v_campo_actual in (v_entry1, v_entry2):
        v_campo_actual.delete(0, tk.END)
    else:
        v_entry1.delete(0, tk.END)
        v_entry2.delete(0, tk.END)

def calcular(v_operacion):
    """Realiza el cálculo indicado."""
    try:
        v_val1 = float(v_entry1.get())
        v_val2 = float(v_entry2.get())

        if v_operacion == '+':
            v_res = v_val1 + v_val2
        elif v_operacion == '-':
            v_res = v_val1 - v_val2
        elif v_operacion == '*':
            v_res = v_val1 * v_val2
        elif v_operacion == '/':
            if v_val2 == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero ")
                return
            v_res = v_val1 / v_val2

        if v_res.is_integer():
            v_lbl_resultado.config(text=f"Resultado: {int(v_res)}")
        else:
            v_lbl_resultado.config(text=f"Resultado: {v_res:.2f}")

    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa números en ambos campos ")

v_ventana = tk.Tk()
v_ventana.title("Calculadora Estética ")
v_ventana.geometry("360x520")
v_ventana.configure(bg="#FFF0F5")
v_ventana.resizable(False, False)

K_COLOR_BOTON_NUM = "#FFE4E1"  
K_COLOR_BOTON_OP = "#FADADD" 
K_COLOR_TEXTO = "#6B4226"   
K_COLOR_ACCENTO = "#D8BFD8"    

v_lbl_titulo = tk.Label(
    v_ventana, text=" Calculadora ", 
    font=("Comic Sans MS", 18, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
v_lbl_titulo.pack(pady=10)

v_frame_entradas = tk.Frame(v_ventana, bg="#FFF0F5")
v_frame_entradas.pack(pady=5)

tk.Label(v_frame_entradas, text="Número 1:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=0, column=0, padx=5, pady=5)
v_entry1 = tk.Entry(v_frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
v_entry1.grid(row=0, column=1, padx=5, pady=5)
v_entry1.focus_set()  

tk.Label(v_frame_entradas, text="Número 2:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=1, column=0, padx=5, pady=5)
v_entry2 = tk.Entry(v_frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
v_entry2.grid(row=1, column=1, padx=5, pady=5)

v_lbl_resultado = tk.Label(
    v_ventana, text="Resultado: -", 
    font=("Segoe UI", 14, "bold"), 
    bg="#FFF0F5", fg="#8B008B"
)
v_lbl_resultado.pack(pady=15)

# Teclado Numérico
v_frame_teclado = tk.Frame(v_ventana, bg="#FFF0F5")
v_frame_teclado.pack()

v_botones = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
    ('0', 3, 1)
]

for (v_texto, v_fila, v_col) in v_botones:
    v_btn = tk.Button(
        v_frame_teclado, text=v_texto, font=("Segoe UI", 12, "bold"),
        width=5, height=1, bg=K_COLOR_BOTON_NUM, fg=K_COLOR_TEXTO,
        activebackground="#FFC0CB", bd=0, relief="flat",
        command=lambda v_t=v_texto: agregar_numero(v_t)
    )
    v_btn.grid(row=v_fila, column=v_col, padx=4, pady=4)

v_btn_borrar = tk.Button(
    v_frame_teclado, text="C ", font=("Segoe UI", 11, "bold"),
    width=5, height=1, bg="#FFB6C1", fg="white",
    activebackground="#FF69B4", bd=0, relief="flat",
    command=borrar_campo
)
v_btn_borrar.grid(row=3, column=0, padx=4, pady=4)

v_btn_punto = tk.Button(
    v_frame_teclado, text=".", font=("Segoe UI", 12, "bold"),
    width=5, height=1, bg=K_COLOR_BOTON_NUM, fg=K_COLOR_TEXTO,
    activebackground="#FFC0CB", bd=0, relief="flat",
    command=lambda: agregar_numero('.')
)
v_btn_punto.grid(row=3, column=2, padx=4, pady=4)

v_frame_operaciones = tk.Frame(v_ventana, bg="#FFF0F5")
v_frame_operaciones.pack(pady=15)

v_ops = [('＋', '+'), ('－', '-'), ('×', '*'), ('÷', '/')]
for v_text_sym, v_symbol in v_ops:
    v_btn_op = tk.Button(
        v_frame_operaciones, text=v_text_sym, font=("Segoe UI", 14, "bold"),
        width=4, height=1, bg=K_COLOR_ACCENTO, fg="white",
        activebackground="#DA70D6", bd=0, relief="flat",
        command=lambda v_s=v_symbol: calcular(v_s)
    )
    v_btn_op.pack(side="left", padx=5)

v_ventana.mainloop()
