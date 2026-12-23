import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    """Genera la tabla de multiplicar del número ingresado."""
    try:
        v_n = int(v_entry_n.get())
        v_txt_resultado.config(state=tk.NORMAL)
        v_txt_resultado.delete("1.0", tk.END)
        
        v_txt_resultado.insert(tk.END, f"--- Tabla del {v_n} ---\n")
        for v_i in range(1, 11):
            v_txt_resultado.insert(tk.END, f"{v_n} x {v_i} = {v_n * v_i}\n")
            
        v_txt_resultado.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero válido ")

v_ventana = tk.Tk()
v_ventana.title("Tabla de Multiplicar ")
v_ventana.geometry("325x420")
v_ventana.configure(bg="#FFF0F5")  
v_ventana.resizable(False, False)

v_lbl_titulo = tk.Label(
    v_ventana, text=" Tablas Mágicas ", 
    font=("Comic Sans MS", 16, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
v_lbl_titulo.pack(pady=12)

v_frame_input = tk.Frame(v_ventana, bg="#FFF0F5")
v_frame_input.pack(pady=5)

v_lbl_num = tk.Label(
    v_frame_input, text="Número:", 
    font=("Segoe UI", 11, "bold"), 
    bg="#FFF0F5", fg="#6B4226"
)
v_lbl_num.pack(side="left", padx=5)

v_entry_n = tk.Entry(
    v_frame_input, font=("Segoe UI", 12), 
    width=8, justify="center", bd=0, 
    relief="flat", highlightbackground="#D8BFD8", highlightthickness=2
)
v_entry_n.pack(side="left", padx=5)
v_entry_n.focus_set()

v_btn_calcular = tk.Button(
    v_ventana, text="Calcular ", 
    font=("Segoe UI", 11, "bold"), 
    bg="#D8BFD8", fg="white", 
    activebackground="#DA70D6", 
    bd=0, relief="flat", padx=10, pady=3,
    command=calcular_tabla
)
v_btn_calcular.pack(pady=10)

v_txt_resultado = tk.Text(
    v_ventana, font=("Segoe UI", 11), 
    width=26, height=12, 
    bg="#FFF8F8", fg="#6B4226", 
    bd=0, relief="flat",
    state=tk.DISABLED
)
v_txt_resultado.pack(pady=5)

v_ventana.mainloop()
