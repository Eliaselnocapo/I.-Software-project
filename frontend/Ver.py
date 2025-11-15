import tkinter as tk
from tkinter import ttk
from backend import animales

def interpretar_peligrosidad(valor):
    """
    Convierte un valor numérico de peligrosidad a su representación textual
    """
    try:
        # Si es un valor numérico directo
        valor_num = int(valor)
        if valor_num == 1:
            return "Bajo"
        elif valor_num == 2:
            return "Medio bajo"
        elif valor_num == 3:
            return "Medio"
        elif valor_num == 4:
            return "Medio Alto"
        elif valor_num == 5:
            return "Alto"
        else:
            return "Desconocido"
    except (ValueError, TypeError):
        # Si ya es un string o no se puede convertir
        return str(valor)

def mostrar_ver(id_animal, ventana_anterior=None):
    ventana = tk.Toplevel()
    ventana.title("Ver Información del Perro")
    ventana.geometry("900x600")
    ventana.configure(bg="white")
    ventana.resizable(False, False)
    datos = animales.obtener_animal_por_id(id_animal)


    def regresar():
        ventana.destroy()
        if ventana_anterior:
            ventana_anterior.deiconify()

    # Botón de regreso
    tk.Button(ventana, text="←", font=("Arial", 14, "bold"), bg="#f44336", fg="white",
              command=regresar).place(x=20, y=20, width=40, height=40)

    # Marco general
    marco = tk.Frame(ventana, bg="#d9d9d9")
    marco.place(x=70, y=30, width=760, height=530)

    # Encabezado
    tk.Label(marco, text="Información básica", bg="#f44336", fg="white",
             font=("Arial", 14, "bold")).place(x=20, y=10, width=720)

    # Imagen (espacio reservado)
    canvas_img = tk.Canvas(marco, width=150, height=150, bg="lightblue", bd=0, highlightthickness=0)
    canvas_img.place(x=30, y=50)

    # Columna izquierda
    etiquetas = [
        ("Nombre", "nombre"),
        ("Tamaño", "tamano"),
        ("Peso", "peso"),
        ("Nivel de peligrosidad", "peligrosidad")
    ]
    for i, (etiqueta, key) in enumerate(etiquetas):
        tk.Label(marco, text=f"{etiqueta}:", font=("Arial", 12), bg="#d9d9d9").place(x=200, y=50 + i*40)
        entry = tk.Entry(marco, font=("Arial", 12), state="readonly",
                         disabledbackground="white", disabledforeground="black", width=20)
        entry.place(x=370, y=50 + i*40)
        entry.config(state="normal")
        
        # Si es peligrosidad, interpretamos el valor
        if key == "peligrosidad":
            # Verificar si tenemos el valor numérico directamente
            valor_peligrosidad = datos.get(key, "")
            # O si tenemos la versión textual
            if not valor_peligrosidad and "peligro" in datos:
                valor_peligrosidad = datos["peligro"]
            else:
                valor_peligrosidad = interpretar_peligrosidad(valor_peligrosidad)
            
            entry.insert(0, valor_peligrosidad)
        else:
            entry.insert(0, datos.get(key, ""))
            
        entry.config(state="readonly")

    # Columna derecha
    etiquetas_d = [
        ("Estatus", "estatus"),
        ("ID", "id"),
        ("Sexo", "sexo"),
        ("Edad", "edad")
    ]
    for i, (etiqueta, key) in enumerate(etiquetas_d):
        tk.Label(marco, text=f"{etiqueta}:", font=("Arial", 12), bg="#d9d9d9").place(x=580, y=50 + i*40)
        entry = tk.Entry(marco, font=("Arial", 12), state="readonly",
                         disabledbackground="white", disabledforeground="black", width=15)
        entry.place(x=660, y=50 + i*40)
        entry.config(state="normal")
        
        # Para el sexo, mejorar la visualización
        if key == "sexo":
            sexo = datos.get(key, "")
            if sexo == "M":
                entry.insert(0, "Macho")
            elif sexo == "H":
                entry.insert(0, "Hembra")
            else:
                entry.insert(0, sexo)
        else:
            entry.insert(0, datos.get(key, ""))
            
        entry.config(state="readonly")

    # Anotaciones
    tk.Label(marco, text="Anotaciones extra:", font=("Arial", 12), bg="#d9d9d9").place(x=30, y=220)
    entry_anotaciones = tk.Entry(marco, font=("Arial", 12), state="readonly",
                                 disabledbackground="white", disabledforeground="black", width=65)
    entry_anotaciones.place(x=180, y=220)
    entry_anotaciones.config(state="normal")
    entry_anotaciones.insert(0, datos.get("anotaciones", ""))
    entry_anotaciones.config(state="readonly")

    # Sección historial médico
    tk.Label(marco, text="Historial médico", bg="#f44336", fg="white",
            font=("Arial", 14, "bold")).place(x=20, y=270, width=720)

    # Mostrar estado de Castrado, Enfermo y Vacunado con "Sí"/"No"
    castrado = datos.get("castrado", 0)
    enfermo = datos.get("enfermo", 0)
    vacunado = datos.get("vacunado", 0)

    tk.Label(marco, text="Castrado: " + ("Sí" if int(castrado) else "No"),
            bg="#d9d9d9", font=("Arial", 12)).place(x=300, y=320)
    tk.Label(marco, text="Enfermo: " + ("Sí" if int(enfermo) else "No"),
            bg="#d9d9d9", font=("Arial", 12)).place(x=430, y=320)
    tk.Label(marco, text="Vacunado: " + ("Sí" if int(vacunado) else "No"),
            bg="#d9d9d9", font=("Arial", 12)).place(x=560, y=320)

    # Historial (todas las vacunas)
    frame_historial = tk.Frame(marco, bg="white")
    frame_historial.place(x=30, y=370, width=690, height=100)

    # Consulta y muestra todas las vacunas en el cuadro blanco
    vacunas = animales.obtener_vacunas_de_animal(id_animal)
    vacunas_list = [f"{v['tipo']} ({v['fecha_aplicacion']})" for v in vacunas]
    txt_historial = tk.Text(frame_historial, font=("Arial", 11), width=80, height=5, state="normal")
    txt_historial.pack(fill="both", expand=True)
    txt_historial.insert("1.0", "\n".join(vacunas_list) if vacunas_list else "No hay vacunas registradas.")
    txt_historial.config(state="disabled")