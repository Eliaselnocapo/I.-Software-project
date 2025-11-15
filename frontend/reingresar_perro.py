# frontend/Reingresar_Perro.py

import tkinter as tk
from tkinter import ttk, messagebox
from backend import animales

def abrir_reingresar_perro(id_animal, nombre_animal, refrescar_tabla=None):
    """
    Abre una ventana para completar los datos de un animal reingresado
    Mantiene el ID y nombre originales, pero permite editar el resto
    """
    ventana = tk.Toplevel()
    ventana.title(f"Reingreso de {nombre_animal}")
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
    tk.Label(marco, text="Completar información del reingreso", bg="#f44336", fg="white",
             font=("Arial", 11, "bold")).pack(fill="x", pady=(0, 10))

    top_frame = tk.Frame(marco, bg="#dcdcdc")
    top_frame.pack(fill="x")

    # Imagen a la izquierda (espacio reservado)
    tk.Label(top_frame, bg="lightblue", width=15, height=8).grid(row=0, column=0, rowspan=4, padx=10)

    # Campos editables (excepto ID y nombre)
    campos_izq = {
        "Raza": tk.Entry(top_frame, width=25),
        "Tamaño": ttk.Combobox(top_frame, values=["Pequeno", "Mediano", "Grande"], width=23),
        "Peso": tk.Entry(top_frame, width=25),
    }
    
    # Etiqueta para ID y Nombre (no editables)
    tk.Label(top_frame, text="ID:", bg="#dcdcdc", width=12).grid(row=0, column=1, sticky="w")
    tk.Label(top_frame, text=str(id_animal), bg="#f0f0f0", width=25, anchor="w", relief="groove").grid(row=0, column=2, pady=2, sticky="w")
    
    tk.Label(top_frame, text="Nombre:", bg="#dcdcdc", width=12).grid(row=1, column=1, sticky="w")
    tk.Label(top_frame, text=nombre_animal, bg="#f0f0f0", width=25, anchor="w", relief="groove").grid(row=1, column=2, pady=2, sticky="w")
    
    # Campos editables (columna izquierda)
    row_index = 2
    for label, entry in campos_izq.items():
        tk.Label(top_frame, text=label + ":", bg="#dcdcdc", width=12).grid(row=row_index, column=1, sticky="w")
        entry.grid(row=row_index, column=2, pady=2, sticky="w")
        row_index += 1

    # Nivel de peligrosidad
    tk.Label(top_frame, text="Nivel de peligrosidad:", bg="#dcdcdc").grid(row=row_index, column=1, sticky="w", pady=(8,0))
    combo_peligro = ttk.Combobox(top_frame, values=["Bajo", "Medio bajo","Medio", "Medio Alto","Alto"], width=22)
    combo_peligro.grid(row=row_index, column=2, sticky="w", pady=(8,0))
    combo_peligro.current(2)  # Predeterminado "Medio"

    # Columna derecha (sexo y edad)
    tk.Label(top_frame, text="Estatus:", bg="#dcdcdc").grid(row=0, column=3, padx=(20, 5), sticky="w")
    tk.Label(top_frame, text="Disponible", bg="#f0f0f0", width=18, anchor="w", relief="groove").grid(row=0, column=4, sticky="w")
    
    # Campos editables derecha
    tk.Label(top_frame, text="Sexo:", bg="#dcdcdc").grid(row=1, column=3, padx=(20, 5), sticky="w")
    combo_sexo = ttk.Combobox(top_frame, values=["M", "H"], width=17)
    combo_sexo.grid(row=1, column=4, sticky="w")
    
    tk.Label(top_frame, text="Edad:", bg="#dcdcdc").grid(row=2, column=3, padx=(20, 5), sticky="w")
    entry_edad = tk.Entry(top_frame, width=20)
    entry_edad.grid(row=2, column=4, sticky="w")

    # Anotaciones extra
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
    
    # Checkboxes para estado médico
    enfermo_var = tk.BooleanVar()
    castrado_var = tk.BooleanVar()
    check_castrado = tk.Checkbutton(medical_frame, text="Castrado", bg="#dcdcdc", variable=castrado_var)
    check_enfermo = tk.Checkbutton(medical_frame, text="Enfermo", bg="#dcdcdc", variable=enfermo_var)
    check_castrado.grid(row=1, column=1, sticky="w", pady=5)
    check_enfermo.grid(row=1, column=2, sticky="w")
    vacunado_var = tk.BooleanVar()
    check_vacunado = tk.Checkbutton(medical_frame, text="Vacunado", bg="#dcdcdc", variable=vacunado_var)
    check_vacunado.grid(row=1, column=4, sticky="w", padx=10)

    def guardar_reingreso():
        try:
            # Validar campos requeridos
            if not campos_izq["Raza"].get() or not combo_sexo.get() or not entry_edad.get():
                messagebox.showwarning("Faltan datos", "Completa los campos obligatorios (Raza, Sexo, Edad).")
                return
                
            # Validar campos numéricos
            try:
                peso = float(campos_izq["Peso"].get())
            except ValueError:
                messagebox.showerror("Error", "El campo 'Peso' debe ser un número válido.")
                return
                
            try:
                edad = int(entry_edad.get())
            except ValueError:
                messagebox.showerror("Error", "El campo 'Edad' debe ser un número entero.")
                return

            # Recopilar datos para actualizar
            raza = campos_izq["Raza"].get()
            tamano = campos_izq["Tamaño"].get()
            sexo = combo_sexo.get()
            anotaciones = texto_extra.get()
            
            # Convertir peligrosidad a número
            peligrosidad = animales.mapear_peligrosidad_numero(combo_peligro.get())
            
            # Estos valores ya son booleanos
            vacunado = vacunado_var.get()
            castrado = castrado_var.get()
            enfermo = enfermo_var.get()
            
            # Actualizar el animal en la base de datos (ID y nombre se mantienen)
            animales.editar_animal(
                id_animal, nombre_animal, edad, raza, tamano, peso, vacunado, 
                castrado, enfermo, sexo, peligrosidad, anotaciones, None  # None para imagen
            )
            
            # Registrar vacuna si se proporcionó
            tipo_vacuna = combo_vacuna.get()
            dia = entry_dia.get()
            mes = entry_mes.get()
            anio = entry_anio.get()
            
            if tipo_vacuna and dia and mes and anio:
                try:
                    fecha_vacuna = f"{anio}-{mes.zfill(2)}-{dia.zfill(2)}"
                    animales.registrar_vacuna(id_animal, tipo_vacuna, fecha_vacuna)
                except Exception as vac_err:
                    messagebox.showwarning("Advertencia", f"El reingreso se completó, pero la vacuna NO se registró:\n{vac_err}")
            
            messagebox.showinfo("Éxito", f"Reingreso de '{nombre_animal}' completado correctamente.")
            ventana.destroy()
            
            # Actualizar la tabla principal si se proporcionó una función
            if refrescar_tabla:
                refrescar_tabla()
                
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo completar el reingreso: {e}")

    # Botón Guardar
    btn_guardar = tk.Button(marco, text="Completar reingreso", bg="#f44336", fg="white",
                          font=("Arial", 11, "bold"), padx=10, pady=5,
                          command=guardar_reingreso)
    btn_guardar.pack(pady=10)

# Demo para probar
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    abrir_reingresar_perro(101, "Firulais")
    root.mainloop()