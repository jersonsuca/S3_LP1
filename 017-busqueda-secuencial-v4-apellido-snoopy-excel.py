import random
import tkinter as tk
from tkinter import filedialog, messagebox
from fpdf import FPDF
import openpyxl

# Lista global para almacenar los registros activos (hasta 10)
v_registros = []
v_ultimo_resultado_texto = ""
v_ultimo_apellido_buscado = ""


# --- DIBUJO Y ANIMACIÓN DE SNOOPY EN CANVAS NATIVO ---
class SnoopyAnimado(tk.Canvas):

  def __init__(self, v_master, **v_kwargs):
    super().__init__(
        v_master, width=120, height=110, highlightthickness=0, **v_kwargs
    )
    self.oreja_arriba = False
    self.dibujar_snoopy()
    self.animar()

  def dibujar_snoopy(self):
    self.delete("all")
    # Sombra suave pastel
    self.create_oval(25, 92, 95, 104, fill="#F8C8DC", outline="")

    # Cuerpo / Cuello y collar rojo
    self.create_oval(45, 72, 75, 96, fill="#FFFFFF", outline="#222222", width=2)
    self.create_rectangle(
        47, 73, 73, 79, fill="#E63946", outline="#222222", width=1.5
    )

    # Cabeza (hocico y cráneo)
    self.create_oval(24, 34, 72, 68, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(46, 20, 88, 66, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(32, 36, 78, 65, fill="#FFFFFF", outline="")

    # Nariz negra brillante
    self.create_oval(20, 42, 31, 51, fill="#222222", outline="#222222")
    self.create_oval(22, 44, 25, 46, fill="#FFFFFF", outline="")

    # Sonrisa tierna
    self.create_arc(
        30, 45, 58, 62, start=200, extent=130, style=tk.ARC, width=2
    )

    # Ojito
    self.create_oval(52, 35, 56, 42, fill="#222222", outline="")

    # Oreja animada
    if self.oreja_arriba:
      self.create_oval(
          68, 32, 96, 62, fill="#222222", outline="#222222", width=2
      )
      self.create_text(
          98, 22, text="<3", fill="#FF69B4", font=("Segoe UI", 10, "bold")
      )
    else:
      self.create_oval(
          66, 38, 86, 76, fill="#222222", outline="#222222", width=2
      )

  def animar(self):
    self.oreja_arriba = not self.oreja_arriba
    self.dibujar_snoopy()
    self.after(650, self.animar)


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_por_apellido_paterno(v_lista_registros, v_apellido_buscar):
  v_resultados_texto = ""
  v_encontrado = 0
  v_n = len(v_lista_registros)

  v_resultados_texto += f"{'iteracion':<12} {'i':<6} {'Apellido Paterno':<18}\n"
  v_resultados_texto += (
      "------------------------------------------------------------\n"
  )

  for v_i in range(v_n):
    v_iteracion = v_i + 1
    v_reg = v_lista_registros[v_i]
    v_paterno_actual = v_reg["paterno"]

    v_coincide = v_paterno_actual.strip().lower() == v_apellido_buscar.strip().lower()

    if v_coincide:
      v_resultados_texto += (
          f"{v_iteracion:<12} {v_i:<6} {v_paterno_actual:<18}    Si\n"
      )
      v_resultados_texto += "\nElemento encontrado:\n"
      v_resultados_texto += f"indice: {v_i}\n"
      v_resultados_texto += f"iteracion: {v_iteracion}\n"
      v_resultados_texto += (
          f"contenido: DNI: {v_reg['dni']} | Apellidos y Nombres: {v_reg['paterno']}"
          f" {v_reg['materno']}, {v_reg['nombre']}\n"
      )
      v_encontrado = 1
      break
    else:
      v_resultados_texto += (
          f"{v_iteracion:<12} {v_i:<6} {v_paterno_actual:<18}    No\n"
      )

  if v_encontrado == 0:
    v_resultados_texto += (
        f"\nEl apellido paterno '{v_apellido_buscar}' no se encuentra en los"
        " registros.\n"
    )

  return v_resultados_texto


# --- CARGAR EXCEL Y EXTRAER 10 ALEATORIOS ---
def cargar_desde_excel():
  animar_boton(v_btn_excel, "#E6E6FA", "#FFB6C1")
  v_ruta_archivo = filedialog.askopenfilename(
      title="Seleccionar archivo Excel",
      filetypes=[("Archivos Excel", "*.xlsx")],
  )
  if not v_ruta_archivo:
    return

  try:
    v_wb = openpyxl.load_workbook(v_ruta_archivo, data_only=True)
    v_hoja = v_wb.active
    v_todos_los_datos = []

    for v_idx, v_fila in enumerate(v_hoja.iter_rows(values_only=True)):
      if not v_fila or len(v_fila) < 4:
        continue
      if v_idx == 0 and str(v_fila[0]).strip().lower() in ["dni", "codigo", "id"]:
        continue

      v_dni = str(v_fila[0]).strip() if v_fila[0] is not None else ""
      v_paterno = str(v_fila[1]).strip() if v_fila[1] is not None else ""
      v_materno = str(v_fila[2]).strip() if v_fila[2] is not None else ""
      v_nombre = str(v_fila[3]).strip() if v_fila[3] is not None else ""

      if v_dni and v_paterno and v_nombre:
        v_todos_los_datos.append((v_dni, v_paterno, v_materno, v_nombre))

    if not v_todos_los_datos:
      messagebox.showerror(
          "Error",
          "No se encontraron filas validas (Columnas: DNI, Paterno, Materno,"
          " Nombre).",
      )
      return

    v_cantidad_muestra = min(10, len(v_todos_los_datos))
    v_seleccionados = random.sample(v_todos_los_datos, v_cantidad_muestra)

    for v_i in range(10):
      v_entradas_dni[v_i].delete(0, tk.END)
      v_entradas_paterno[v_i].delete(0, tk.END)
      v_entradas_materno[v_i].delete(0, tk.END)
      v_entradas_nombre[v_i].delete(0, tk.END)

      if v_i < len(v_seleccionados):
        v_entradas_dni[v_i].insert(0, v_seleccionados[v_i][0])
        v_entradas_paterno[v_i].insert(0, v_seleccionados[v_i][1])
        v_entradas_materno[v_i].insert(0, v_seleccionados[v_i][2])
        v_entradas_nombre[v_i].insert(0, v_seleccionados[v_i][3])

    guardar_registros(silencioso=True)
    messagebox.showinfo(
        "Excel Cargado",
        f"Se leyeron {len(v_todos_los_datos)} registros y se seleccionaron"
        f" {v_cantidad_muestra} aleatorios.",
    )
  except Exception as e:
    messagebox.showerror("Error al leer Excel", f"Detalle: {e}")


# --- EXPORTAR RESULTADO DE BÚSQUEDA A PDF ---
def descargar_pdf():
  animar_boton(btn_pdf, "#FFD1DC", "#D8BFD8")
  if not v_ultimo_resultado_texto:
    messagebox.showwarning(
        "Sin datos", "Primero realice una busqueda para poder descargar el PDF."
    )
    return

  v_ruta_guardado = filedialog.asksaveasfilename(
      defaultextension=".pdf",
      filetypes=[("Archivo PDF", "*.pdf")],
      initialfile=f"Busqueda_{v_ultimo_apellido_buscado}.pdf",
      title="Guardar reporte en PDF",
  )
  if not v_ruta_guardado:
    return

  try:
    v_pdf = FPDF()
    v_pdf.add_page()

    v_pdf.set_fill_color(255, 228, 225)
    v_pdf.set_text_color(138, 43, 226)
    v_pdf.set_font("Arial", "B", 15)
    v_pdf.cell(
        0,
        12,
        "Reporte de Busqueda Secuencial",
        ln=True,
        align="C",
        fill=True,
    )
    v_pdf.ln(6)

    v_pdf.set_text_color(40, 40, 40)
    v_pdf.set_font("Courier", size=10)

    for v_linea in v_ultimo_resultado_texto.split("\n"):
      v_linea_segura = v_linea.encode("latin-1", "replace").decode("latin-1")
      v_pdf.cell(0, 6, v_linea_segura, ln=True)

    v_pdf.output(v_ruta_guardado)
    messagebox.showinfo(
        "PDF Guardado", "El reporte PDF se descargo correctamente."
    )
  except Exception as e:
    messagebox.showerror("Error", f"No se pudo generar el PDF: {e}")


# --- ANIMACIONES DE INTERFAZ ---
def animar_boton(v_btn, v_color_original, v_color_animacion):
  v_btn.config(bg=v_color_animacion)
  v_root.after(120, lambda: v_btn.config(bg="#FFFFFF"))
  v_root.after(240, lambda: v_btn.config(bg=v_color_original))


def mostrar_texto_animado(v_texto_completo, v_index=0):
  if v_index == 0:
    txt_resultado.config(state=tk.NORMAL)
    txt_resultado.delete("1.0", tk.END)

  if v_index < len(v_texto_completo):
    txt_resultado.insert(tk.END, v_texto_completo[v_index])
    txt_resultado.see(tk.END)
    v_root.after(4, lambda: mostrar_texto_animado(v_texto_completo, v_index + 1))
  else:
    txt_resultado.config(state=tk.DISABLED)


# --- GUARDAR Y BUSCAR ---
def guardar_registros(silencioso=False):
  global v_registros
  v_registros = []
  if not silencioso:
    animar_boton(btn_guardar, "#D8BFD8", "#FFB6C1")

  for v_i in range(10):
    v_dni = v_entradas_dni[v_i].get().strip()
    v_paterno = v_entradas_paterno[v_i].get().strip()
    v_materno = v_entradas_materno[v_i].get().strip()
    v_nombre = v_entradas_nombre[v_i].get().strip()

    if v_dni and v_paterno and v_nombre:
      v_registros.append({
          "dni": v_dni,
          "paterno": v_paterno,
          "materno": v_materno,
          "nombre": v_nombre,
      })

  if not v_registros:
    if not silencioso:
      messagebox.showerror("Error", "Debe ingresar al menos un registro valido.")
    return

  if not silencioso:
    messagebox.showinfo(
        "Exito", f"Se guardaron {len(v_registros)} registros activos."
    )


def ejecutar_busqueda():
  global v_ultimo_resultado_texto, v_ultimo_apellido_buscado
  animar_boton(btn_ejecutar, "#D8BFD8", "#FFB6C1")

  if not v_registros:
    guardar_registros(silencioso=True)
    if not v_registros:
      messagebox.showwarning(
          "Advertencia", "Cargue un Excel o ingrese datos primero."
      )
      return

  v_apellido_buscar = entrada_buscar.get().strip()
  if not v_apellido_buscar:
    messagebox.showerror("Error", "Ingrese un apellido paterno para buscar.")
    return

  v_texto_inicial = (
      f"Registros activos en memoria: {len(v_registros)} elementos\n"
      f"Buscar Apellido Paterno: {v_apellido_buscar}\n\n"
  )
  v_salida_tabla = buscar_por_apellido_paterno(v_registros, v_apellido_buscar)

  v_ultimo_apellido_buscado = v_apellido_buscar
  v_ultimo_resultado_texto = v_texto_inicial + v_salida_tabla

  mostrar_texto_animado(v_ultimo_resultado_texto)


# --- CONFIGURACIÓN DE LA VENTANA PRINCIPAL ---
v_root = tk.Tk()
v_root.title("Busqueda Secuencial - Snoopy & Excel")
v_root.geometry("780x880")
v_root.config(bg="#FFF0F5")

v_frame_header = tk.Frame(v_root, bg="#FFE4E1", bd=2, relief="groove")
v_frame_header.pack(pady=10, fill="x", padx=15)

v_snoopy = SnoopyAnimado(v_frame_header, bg="#FFE4E1")
v_snoopy.pack(side=tk.LEFT, padx=15)

v_frame_titulos = tk.Frame(v_frame_header, bg="#FFE4E1")
v_frame_titulos.pack(side=tk.LEFT, expand=True, fill="both", pady=10)

v_lbl_titulo = tk.Label(
    v_frame_titulos,
    text="Busqueda Secuencial Interactiva",
    font=("Segoe UI", 16, "bold"),
    bg="#FFE4E1",
    fg="#8A2BE2",
)
v_lbl_titulo.pack(anchor="w")

v_lbl_subtitulo = tk.Label(
    v_frame_titulos,
    text="Importacion aleatoria desde Excel (10 registros) y reporte PDF",
    font=("Segoe UI", 9, "italic"),
    bg="#FFE4E1",
    fg="#6A5ACD",
)
v_lbl_subtitulo.pack(anchor="w", pady=2)

v_btn_excel = tk.Button(
    v_frame_titulos,
    text="Adjuntar Excel (.xlsx) - 10 Aleatorios",
    command=cargar_desde_excel,
    bg="#E6E6FA",
    fg="#4B0082",
    font=("Segoe UI", 9, "bold"),
    padx=10,
    pady=4,
    relief="raised",
)
v_btn_excel.pack(anchor="w", pady=6)

v_frame_form = tk.LabelFrame(
    v_root,
    text=" Muestra Activa (10 Registros) ",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=8,
)
v_frame_form.pack(pady=4, padx=15, fill="x")

tk.Label(
    v_frame_form, text="DNI", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=1, padx=5)
tk.Label(
    v_frame_form, text="A. Paterno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=2, padx=5)
tk.Label(
    v_frame_form, text="A. Materno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=3, padx=5)
tk.Label(
    v_frame_form,
    text="Nombres",
    bg="#FFE4E1",
    font=("Segoe UI", 9, "bold"),
).grid(row=0, column=4, padx=5)

v_entradas_dni = []
v_entradas_paterno = []
v_entradas_materno = []
v_entradas_nombre = []

v_ejemplos_iniciales = [
    ("45123456", "Churata", "Yucra", "Licia D' Aline"),
    ("78451236", "Mamani", "Roque", "Reynaldo"),
    ("12345678", "Condori", "Vilca", "Jorge Luis"),
    ("98765432", "Perez", "Gomez", "Ana Maria"),
    ("45678912", "Quispe", "Flores", "Carlos Alberto"),
]

for v_i in range(10):
  tk.Label(
      v_frame_form, text=f"[{v_i}]", bg="#FFE4E1", font=("Segoe UI", 8, "bold")
  ).grid(row=v_i + 1, column=0, sticky="w", pady=2)

  v_e_dni = tk.Entry(v_frame_form, width=11, font=("Segoe UI", 9))
  v_e_dni.grid(row=v_i + 1, column=1, padx=5, pady=2)
  v_entradas_dni.append(v_e_dni)

  v_e_pat = tk.Entry(v_frame_form, width=14, font=("Segoe UI", 9))
  v_e_pat.grid(row=v_i + 1, column=2, padx=5, pady=2)
  v_entradas_paterno.append(v_e_pat)

  v_e_mat = tk.Entry(v_frame_form, width=14, font=("Segoe UI", 9))
  v_e_mat