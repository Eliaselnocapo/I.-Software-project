# Cambios para Agregar_Perro.py

# 1. Añadir importación al principio del archivo
import tkinter as tk
from tkinter import ttk, messagebox
from backend import animales
from backend.fotos import guardar_imagen_redimensionada, seleccionar_y_guardar_imagen, mostrar_imagen_en_canvas

def abrir_agregar_perro(refrescar_tabla=None):
    ventana = tk.Toplevel()
    ventana.title("Agregar Perro")
    ventana.geometry("950x520")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Botón de regreso
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                         bg="#f44336", fg="white", bd=0,
                         command=ventana.destroy)
    btn_regresar.place(x=25, y=5, width=30, height=30)

    marco = tk.Frame(ventana, bg="#dcdcdc", padx=15, pady=15)
    marco.place(relx=0.5, rely=0.52, anchor="center", width=900, height=470)

    # Información básica
    tk.Label(marco, text="Información básica", bg="#f44336", fg="white",
             font=("Arial", 11, "bold")).pack(fill="x", pady=(0, 10))

    top_frame = tk.Frame(marco, bg="#dcdcdc")
    top_frame.pack(fill="x")

    # Canvas para la imagen y botón para seleccionar
    foto_canvas = tk.Canvas(top_frame, bg="lightblue", width=120, height=120)
    foto_canvas.grid(row=0, column=0, rowspan=4, padx=10)
    
    # Variable para guardar la ruta de la imagen seleccionada
    ruta_imagen_seleccionada = tk.StringVar()
    
    # Botón para seleccionar imagen
    def seleccionar_imagen():
        ruta = seleccionar_y_guardar_imagen()
        if ruta:
            ruta_imagen_seleccionada.set(ruta)
            mostrar_imagen_en_canvas(foto_canvas, ruta)
    
    btn_seleccionar_imagen = tk.Button(top_frame, text="+", font=("Arial", 16, "bold"), 
                                       bg="#4CAF50", fg="white", command=seleccionar_imagen)
    btn_seleccionar_imagen.grid(row=4, column=0)

    campos_izq = {
        "Nombre": tk.Entry(top_frame, width=25),
        "Raza": tk.Entry(top_frame, width=25),
        "Tamaño": ttk.Combobox(top_frame, values=["Pequeno", "Mediano", "Grande"], width=23),
        "Peso": tk.Entry(top_frame, width=25),
    }
    for i, (label, entry) in enumerate(campos_izq.items()):
        tk.Label(top_frame, text=label + ":", bg="#dcdcdc", width=12).grid(row=i, column=1, sticky="w")
        entry.grid(row=i, column=2, pady=2, sticky="w")


    # Asume que después del último campo a la izquierda (row=3) va peligrosidad en row=4
    tk.Label(top_frame, text="Nivel de peligrosidad:", bg="#dcdcdc").grid(row=4, column=1, sticky="w", pady=(8,0))
    combo_peligro = ttk.Combobox(top_frame, values=["Bajo", "Medio bajo","Medio", "Medio Alto","Alto"], width=22)
    combo_peligro.grid(row=4, column=2, sticky="w", pady=(8,0))



    labels_visuales=["Estatus","ID"]
    labels_editables=["M/H", "Edad"]
    campos_der = {}
    for i, label in enumerate(labels_visuales):
        tk.Label(top_frame, text=label + ":", bg="#dcdcdc").grid(row=i, column=3, padx=(20, 5), sticky="w")
        valor = "Disponible" if label == "Estatus" else "Auto"
        entry = tk.Label(top_frame, text=valor, bg="#f0f0f0", width=18, anchor="w", relief="groove")
        entry.grid(row=i, column=4, sticky="w")
        campos_der[label] = entry

    for i, label in enumerate(labels_editables, start=len(labels_visuales)):
        tk.Label(top_frame, text=label + ":", bg="#dcdcdc").grid(row=i, column=3, padx=(20, 5), sticky="w")
        if label == "M/H":
            entry = ttk.Combobox(top_frame, values=["M", "H"], width=20)
        else:
            entry = tk.Entry(top_frame, width=20)
        entry.grid(row=i, column=4, sticky="w")
        campos_der[label] = entry




    tk.Label(marco, text="Anotaciones extra:", bg="#dcdcdc").pack(anchor="w", padx=5, pady=(10, 0))
    texto_extra = tk.Entry(marco, font=("Arial", 10), width=120)
    texto_extra.pack(pady=5)

    # Historial médico
    tk.Label(marco, text="Historial médico", bg="#f44336", fg="white",
             font=("Arial", 11, "bold")).pack(fill="x", pady=(15, 10))

    medical_frame = tk.Frame(marco, bg="#dcdcdc")
    medical_frame.pack()

    tk.Label(medical_frame, text="Vacuna:", bg="#dcdcdc").grid(row=0, column=0, sticky="w")
    combo_vacuna = ttk.Combobox(medical_frame, values=["Rabia", "Moquillo", "Parvovirus"], width=22)
    combo_vacuna.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(medical_frame, text="Fecha:", bg="#dcdcdc").grid(row=0, column=2, padx=(20, 5))
    entry_dia = tk.Entry(medical_frame, width=5)
    entry_mes = tk.Entry(medical_frame, width=5)
    entry_anio = tk.Entry(medical_frame, width=8)
    entry_dia.grid(row=0, column=3)
    entry_mes.grid(row=0, column=4)
    entry_anio.grid(row=0, column=5)
    
    
    enfermo_var = tk.BooleanVar()
    castrado_var=tk.BooleanVar()
    check_castrado = tk.Checkbutton(medical_frame, text="Castrado", bg="#dcdcdc",variable=castrado_var)
    check_enfermo = tk.Checkbutton(medical_frame, text="Enfermo", bg="#dcdcdc",variable= enfermo_var)
    check_castrado.grid(row=1, column=1, sticky="w", pady=5)
    check_enfermo.grid(row=1, column=2, sticky="w")
    vacunado_var = tk.BooleanVar()
    check_vacunado = tk.Checkbutton(medical_frame, text="Vacunado", bg="#dcdcdc", variable=vacunado_var)
    check_vacunado.grid(row=1, column=4, sticky="w", padx=10)  # Puedes ajustar el row/column como prefieras

    def guardar_perro():
        try:
            nombre = campos_izq["Nombre"].get()
            tamano = campos_izq["Tamaño"].get()
            
            if campos_izq["Peso"].get() == "":
                messagebox.showerror("Error", "El campo 'Peso (kg)' no puede estar vacío.")
                return
            
            if campos_der["Edad"].get() == "":
                messagebox.showerror("Error", "El campo 'Edad' no puede estar vacío.")
                return
                
            try:
                peso = float(campos_izq["Peso"].get())
            except ValueError:
                messagebox.showerror("Error", "El campo 'Peso (kg)' debe ser un número válido.")
                return
                
            try:
                edad = int(campos_der["Edad"].get())
            except ValueError:
                messagebox.showerror("Error", "El campo 'Edad' debe ser un número entero.")
                return
                
            raza = campos_izq["Raza"].get() 
            sexo = campos_der["M/H"].get()
            
            # Usar la función de mapeo para la peligrosidad
            peligrosidad = animales.mapear_peligrosidad_numero(combo_peligro.get())

            if not nombre or not raza or not tamano or not sexo:
                messagebox.showwarning("Faltan datos", "Completa todos los campos obligatorios.")
                return

            # Estos valores ya son booleanos correctos
            vacunado = vacunado_var.get()
            castrado = castrado_var.get()
            enfermo = enfermo_var.get()
            anotaciones = texto_extra.get()
            
            # Obtener la ruta de la imagen si se seleccionó
            imagen = ruta_imagen_seleccionada.get() if ruta_imagen_seleccionada.get() else None

            # Llama al backend para registrar
            animales.registrar_animal(
                nombre, edad, raza, tamano, peso, vacunado, castrado, enfermo,
                sexo, peligrosidad, anotaciones, imagen
            )

            try:
                # 1. Obtener el id del último animal registrado
                id_animal = animales.obtener_ultimo_id_animal()

                # 2. Recoger datos de la vacuna
                tipo_vacuna = combo_vacuna.get()
                dia = entry_dia.get()
                mes = entry_mes.get()
                anio = entry_anio.get()

                # 3. Si hay datos de vacuna, guardarla
                if tipo_vacuna and dia and mes and anio:
                    fecha_vacuna = f"{anio}-{mes.zfill(2)}-{dia.zfill(2)}"
                    animales.registrar_vacuna(id_animal, tipo_vacuna, fecha_vacuna)
                    
                # 4. Si se seleccionó una imagen pero no se pasó al registrar, actualizar ahora
                if imagen and id_animal:
                    # Esto es redundante ya que la imagen se pasó al registrar, pero lo dejamos por si cambia el flujo
                    animales.actualizar_imagen_animal(id_animal, imagen)
            except Exception as vac_err:
                # Si falla la vacuna, avisa pero no detiene el registro principal
                messagebox.showwarning("Advertencia", f"La mascota se guardó, pero la vacuna NO se registró:\n{vac_err}")

            messagebox.showinfo("Guardado", "Mascota guardada correctamente")
            ventana.destroy()
            if refrescar_tabla:
                refrescar_tabla()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar los datos: {e}")

    # Botón Guardar con mensaje
    tk.Button(marco, text="Guardar", bg="#f44336", fg="white",
              font=("Arial", 11, "bold"), padx=10, pady=5,
              command=guardar_perro
              ).pack(pady=10)

# Ejecutar individualmente
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    abrir_agregar_perro()
    root.mainloop()