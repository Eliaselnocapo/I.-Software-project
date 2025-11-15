import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from backend import animales
from backend.fotos import seleccionar_y_guardar_imagen, mostrar_imagen_en_canvas
import os

def placeholder_entry(entry, placeholder):
    entry.insert(0, placeholder)
    entry.config(fg="#888888", font=("Arial", 10, "italic"))
    entry._has_placeholder = True

    def on_focus_in(event):
        if getattr(entry, "_has_placeholder", False):
            entry.delete(0, "end")
            entry.config(fg="#000000", font=("Arial", 11, "normal"))
            entry._has_placeholder = False

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="#888888", font=("Arial", 10, "italic"))
            entry._has_placeholder = True

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

def abrir_editar_perro(datos, refrescar_tabla=None):
    ventana = tk.Toplevel()
    ventana.title("Editar Perro")
    ventana.geometry("950x540")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Marco principal sin scrollbar
    marco_principal = tk.Frame(ventana, bg="white", padx=20, pady=20)
    marco_principal.pack(fill="both", expand=True)

    # Variable para almacenar la ruta de la imagen (nueva)
    ruta_imagen_var = tk.StringVar()
    if 'imagen' in datos and datos['imagen']:
        ruta_imagen_var.set(datos['imagen'])

    # Definir la función guardar cambios aquí para que esté disponible para ambos botones
    def guardar_cambios():
        try:
            # Verificar si se realizaron cambios
            cambios_realizados = False
            
            valores = {}
            for key, entry in entries.items():
                value = entry.get()
                if getattr(entry, "_has_placeholder", False):
                    # Si tiene placeholder, usar valor original
                    value = datos.get(key, "")
                valores[key] = value

            # Solo validar campos que han cambiado realmente
            for key in ["peso", "edad"]:
                if valores[key] == "":
                    # Si está vacío, usar el valor original de los datos
                    valores[key] = datos.get(key, "")
                else:
                    # Solo validar si el valor cambió
                    if str(valores[key]) != str(datos.get(key, "")):
                        cambios_realizados = True
                        # Validar solo si cambió
                        if key == "peso":
                            try:
                                valores[key] = float(valores[key])
                            except ValueError:
                                messagebox.showerror("Error", "El campo 'Peso (kg)' debe ser un número válido.")
                                return
                        elif key == "edad":
                            try:
                                valores[key] = int(valores[key])
                            except ValueError:
                                messagebox.showerror("Error", "El campo 'Edad' debe ser un número entero.")
                                return
                    else:
                        # Si no cambió, usar el valor original (puede ser número)
                        valores[key] = datos.get(key, "")

            # Verificar cambios en otros campos de texto
            for key in ["nombre", "raza", "tamano", "sexo"]:
                if str(valores[key]) != str(datos.get(key, "")):
                    cambios_realizados = True

            anotaciones = texto_extra.get("1.0", "end-1c")
            if anotaciones != datos.get("anotaciones", ""):
                cambios_realizados = True
            else:
                anotaciones = datos.get("anotaciones", "")
            
            # Usar la función de backend para mapear
            peligrosidad = animales.mapear_peligrosidad_numero(combo_peligro.get())
            
            # Verificar si cambió la peligrosidad
            if peligrosidad != datos.get("peligrosidad"):
                cambios_realizados = True
                
            enfermo = combo_enfermo.get() == "Sí"
            if enfermo != datos.get("enfermo", False):
                cambios_realizados = True
                
            castrado = combo_castrado.get() == "Sí"
            if castrado != datos.get("castrado", False):
                cambios_realizados = True

            # Verificar cambios en la imagen (nueva funcionalidad)
            nueva_imagen = ruta_imagen_var.get()
            if nueva_imagen != datos.get('imagen', ''):
                cambios_realizados = True

            # Verificar cambios en vacunas
            for tipo, entry_fecha in vacuna_widgets:
                fecha_str = entry_fecha.get()
                if not getattr(entry_fecha, "_has_placeholder", False):
                    cambios_realizados = True
                    break

            # Solo proceder si hubo cambios
            if not cambios_realizados:
                messagebox.showinfo("Sin cambios", "No se detectaron cambios para guardar.")
                return

            # Convertir valores finales para la base de datos
            # Asegurar que peso y edad sean números
            if isinstance(valores["peso"], str):
                try:
                    valores["peso"] = float(valores["peso"])
                except:
                    valores["peso"] = float(datos.get("peso", 0))
                    
            if isinstance(valores["edad"], str):
                try:
                    valores["edad"] = int(valores["edad"])
                except:
                    valores["edad"] = int(datos.get("edad", 0))

            # Llamada a la API para actualizar (modificada para incluir imagen)
            animales.editar_animal(
                int(valores["id"]), valores["nombre"], int(valores["edad"]), valores["raza"],
                valores["tamano"], float(valores["peso"]), datos.get("vacunado", False),
                castrado, enfermo, valores["sexo"][0], peligrosidad, anotaciones, nueva_imagen
            )
            
            # Actualiza vacunas
            for tipo, entry_fecha in vacuna_widgets:
                fecha_str = entry_fecha.get()
                if getattr(entry_fecha, "_has_placeholder", False) and entry_fecha._placeholder_text.startswith("DD/MM/AAAA"):
                    # Si solo tiene el formato de placeholder, no hacer nada
                    continue
                elif getattr(entry_fecha, "_has_placeholder", False):
                    fecha_str = ""  # No cambiar si no editó
                if fecha_str:
                    try:
                        # Validar formato de fecha
                        if not validar_formato_fecha(fecha_str):
                            messagebox.showerror("Error", f"El formato de fecha para {tipo} es incorrecto. Use DD/MM/AAAA")
                            return
                            
                        d, m, a = map(int, fecha_str.split("/"))
                        fecha_db = f"{a}-{m:02d}-{d:02d}"
                        animales.registrar_vacuna(int(valores["id"]), tipo, fecha_db)
                    except Exception as e:
                        messagebox.showerror("Error", f"Error al guardar fecha de vacuna {tipo}: {e}")
                        return
                        
            messagebox.showinfo("Éxito", "Perro actualizado correctamente.")
            ventana.destroy()
            if refrescar_tabla:
                refrescar_tabla()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar el animal: {e}")
    
    # Función para validar formato de fecha
    def validar_formato_fecha(fecha_str):
        if not fecha_str:
            return True
            
        try:
            # Verificar formato DD/MM/AAAA
            if len(fecha_str.split("/")) != 3:
                return False
                
            d, m, a = map(int, fecha_str.split("/"))
            
            # Validaciones básicas
            if not (1 <= d <= 31 and 1 <= m <= 12 and 1000 <= a <= 9999):
                return False
                
            # Validar días según mes
            dias_por_mes = [0, 31, 29 if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0) else 28, 
                            31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            if d > dias_por_mes[m]:
                return False
                
            return True
        except:
            return False

    # Sección superior: información básica
    marco_info = tk.Frame(marco_principal, bg="white")
    marco_info.pack(fill="x", pady=(0, 15))

    # Columnas izquierda y derecha
    col_izquierda = tk.Frame(marco_info, bg="white")
    col_izquierda.pack(side="left", fill="y", padx=(0, 20))
    
    # NUEVA SECCIÓN: Frame para la imagen en la parte superior izquierda
    imagen_frame = tk.Frame(col_izquierda, bg="white")
    imagen_frame.pack(side="top", anchor="nw", pady=(0, 15))
    
    # Canvas para mostrar la imagen
    foto_canvas = tk.Canvas(imagen_frame, width=120, height=120, bg="white", relief="groove", bd=2, highlightthickness=1, highlightbackground="gray")
    foto_canvas.pack()
    
    # Mostrar imagen existente si la hay (MISMO MÉTODO QUE FUNCIONA EN CATÁLOGO)
    imagen_ruta = datos.get("imagen", None)
    print(f"🔍 DEBUG EDITAR: Imagen en BD: {imagen_ruta}")

    if imagen_ruta:
        from backend.fotos import obtener_ruta_completa_imagen
        from PIL import Image, ImageTk
        
        ruta_completa = obtener_ruta_completa_imagen(imagen_ruta)
        print(f"🔍 DEBUG EDITAR: Ruta completa: {ruta_completa}")
        
        # Si la ruta en BD ya es completa, usarla directamente
        if not ruta_completa and os.path.isabs(imagen_ruta):
            ruta_completa = imagen_ruta
            print(f"🔍 DEBUG EDITAR: Usando ruta BD directa: {ruta_completa}")

        # Cargar imagen si existe (EXACTAMENTE COMO EN CATÁLOGO)
        if ruta_completa and os.path.exists(ruta_completa):
            try:
                print(f"✅ DEBUG EDITAR: Cargando imagen: {ruta_completa}")
                
                # Cargar imagen
                imagen = Image.open(ruta_completa)
                imagen.thumbnail((120, 120), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(imagen)
                
                # Limpiar canvas completamente y mostrar imagen
                foto_canvas.delete("all")
                foto_canvas.create_image(60, 60, image=photo)
                
                # Referencia adicional en el canvas
                foto_canvas.image = photo
                
                print(f"✅ DEBUG EDITAR: Imagen mostrada correctamente")
                
            except Exception as e:
                print(f"❌ ERROR EDITAR al cargar imagen: {e}")
                foto_canvas.delete("all")
                foto_canvas.create_rectangle(5, 5, 115, 115, fill="#ffcccc", outline="red")
                foto_canvas.create_text(60, 60, text="Error al\ncargar imagen", fill="red", font=("Arial", 9))
        else:
            # Sin imagen, mostrar placeholder
            print(f"❌ DEBUG EDITAR: Imagen no encontrada: {ruta_completa}")
            foto_canvas.delete("all")
            foto_canvas.create_rectangle(5, 5, 115, 115, fill="#f0f0f0", outline="#cccccc")
            foto_canvas.create_text(60, 60, text="Imagen no\nencontrada", fill="#666666", font=("Arial", 9))
    else:
        # No hay imagen en BD
        print(f"ℹ️ DEBUG EDITAR: No hay imagen en BD")
        foto_canvas.delete("all")
        foto_canvas.create_rectangle(5, 5, 115, 115, fill="#f0f0f0", outline="#cccccc")
        foto_canvas.create_text(60, 60, text="Sin imagen", fill="#666666", font=("Arial", 10))
    
    # Función para seleccionar nueva imagen
    def seleccionar_nueva_imagen():
        id_animal = datos.get('id')
        ruta = seleccionar_y_guardar_imagen(id_animal)
        if ruta:
            ruta_imagen_var.set(ruta)
            mostrar_imagen_en_canvas(foto_canvas, ruta, 120, 120)
    
    # Botón para cambiar imagen (colocado justo debajo del canvas)
    btn_cambiar_imagen = tk.Button(imagen_frame, text="Cambiar imagen", bg="#4CAF50", fg="white",
                                font=("Arial", 9), command=seleccionar_nueva_imagen, width=12)
    btn_cambiar_imagen.pack(pady=5)
    
    col_derecha = tk.Frame(marco_info, bg="white")
    col_derecha.pack(side="left", fill="y")

    # Campos de información básica - Columna izquierda
    labels_izq = ["Estatus", "ID", "Sexo", "Tamaño", "Nombre", "Edad", "Peso (kg)", "Raza"]
    keys_izq = ["estatus", "id", "sexo", "tamano", "nombre", "edad", "peso", "raza"]
    entries = {}

    for i, (label, key) in enumerate(zip(labels_izq, keys_izq)):
        frame = tk.Frame(col_izquierda, bg="white")
        frame.pack(anchor="w", pady=4)
        
        tk.Label(frame, text=label + ":", bg="white", width=10, anchor="e").pack(side="left", padx=(0, 5))
        entry = tk.Entry(frame, width=20)
        placeholder_entry(entry, str(datos.get(key, "")))
        entry.pack(side="left")
        entries[key] = entry

    # Campos de la columna derecha
    # Peligrosidad (ACTUALIZADO A 5 NIVELES)
    frame_peligro = tk.Frame(col_derecha, bg="white")
    frame_peligro.pack(anchor="w", pady=4)
    tk.Label(frame_peligro, text="Nivel de peligrosidad:", bg="white").pack(side="left", padx=(0, 5))
    combo_peligro = ttk.Combobox(frame_peligro, values=["Bajo", "Medio bajo", "Medio", "Medio Alto", "Alto"], width=15)
    
    # Configurar peligrosidad
    if "peligro" in datos:
        peligro_texto = datos["peligro"]
    elif "peligrosidad" in datos:
        peligro_texto = animales.mapear_peligrosidad_texto(datos["peligrosidad"])
    else:
        peligro_texto = "Medio"  # Valor predeterminado
    
    combo_peligro.set(peligro_texto)
    combo_peligro.pack(side="left")

    # Enfermo
    frame_enfermo = tk.Frame(col_derecha, bg="white")
    frame_enfermo.pack(anchor="w", pady=4)
    tk.Label(frame_enfermo, text="¿Enfermo?:", bg="white").pack(side="left", padx=(0, 5))
    combo_enfermo = ttk.Combobox(frame_enfermo, values=["Sí", "No"], width=15)
    combo_enfermo.set("Sí" if datos.get("enfermo", False) else "No")
    combo_enfermo.pack(side="left")

    # Castrado
    frame_castrado = tk.Frame(col_derecha, bg="white")
    frame_castrado.pack(anchor="w", pady=4)
    tk.Label(frame_castrado, text="Castrado:", bg="white").pack(side="left", padx=(0, 5))
    combo_castrado = ttk.Combobox(frame_castrado, values=["Sí", "No"], width=15)
    combo_castrado.set("Sí" if datos.get("castrado", False) else "No")
    combo_castrado.pack(side="left")

    # VACUNAS - Movidas aquí debajo de Castrado
    # Marco para vacunas en la columna derecha
    marco_vacunas_derecha = tk.Frame(col_derecha, bg="white")
    marco_vacunas_derecha.pack(anchor="w", pady=(15, 0), fill="x")
    
    # Obtener datos de vacunas
    id_animal = int(datos.get("id"))
    vacunas = animales.obtener_vacunas_de_animal(id_animal)
    vacuna_types = ["Rabia", "Moquillo", "Parvovirus"]
    vacuna_widgets = []
    
    # Verificar si hay vacunas registradas
    tiene_vacunas = len(vacunas) > 0

    # Frame para el título de vacunas con indicador
    frame_titulo_vacunas = tk.Frame(marco_vacunas_derecha, bg="#f44336")
    frame_titulo_vacunas.pack(fill="x")

    # Título "Historial de vacunas" 
    tk.Label(frame_titulo_vacunas, text="Historial de vacunas", bg="#f44336", fg="white",
            font=("Arial", 10, "bold"), pady=3).pack(side="left", padx=5)

    # Indicador de vacunación
    indicador_vacuna = tk.Label(frame_titulo_vacunas, 
                            text=f"Vacunado: {'Sí' if tiene_vacunas else 'No'}", 
                            bg="#f44336", fg="white",
                            font=("Arial", 9))
    indicador_vacuna.pack(side="right", padx=5)
    
    # Contenedor para los tipos de vacunas (versión compacta)
    contenedor_vacunas = tk.Frame(marco_vacunas_derecha, bg="white")
    contenedor_vacunas.pack(fill="x", pady=5)

    # Crear un frame por cada tipo de vacuna (en filas para ahorrar espacio)
    for i, tipo in enumerate(vacuna_types):
        frame_vacuna = tk.Frame(contenedor_vacunas, bd=1, relief="solid", bg="white")
        frame_vacuna.pack(fill="x", pady=2)
        
        # Título de la vacuna y fecha en la misma línea
        frame_contenido = tk.Frame(frame_vacuna, bg="white")
        frame_contenido.pack(fill="x", padx=5, pady=3)
        
        tk.Label(frame_contenido, text=f"{tipo}:", bg="white", 
                font=("Arial", 9, "bold"), width=10, anchor="w").pack(side="left")
        
        entry_fecha = tk.Entry(frame_contenido, width=12, font=("Arial", 9))
        
        fecha = ""
        for v in vacunas:
            if v["tipo"] == tipo:
                fecha = v["fecha_aplicacion"].strftime("%d/%m/%Y")
        
        # Si no hay fecha previa, mostrar formato esperado
        if not fecha:
            placeholder_entry(entry_fecha, "DD/MM/AAAA")
            entry_fecha._placeholder_text = "DD/MM/AAAA"
        else:
            placeholder_entry(entry_fecha, fecha)
            entry_fecha._placeholder_text = fecha
            
        entry_fecha.pack(side="left", padx=5)
        vacuna_widgets.append((tipo, entry_fecha))
        
        # Botón para registrar comprobante (más pequeño)
        def crear_funcion_registrar_comprobante(tipo_vacuna, id_animal):
            def registrar_comprobante():
                try:
                    if animales.registrar_comprobante_vacuna(id_animal, tipo_vacuna):
                        messagebox.showinfo("Éxito", f"Comprobante de {tipo_vacuna} registrado correctamente")
                    else:
                        messagebox.showerror("Error", "No se pudo registrar el comprobante")
                except Exception as e:
                    messagebox.showerror("Error", f"No se pudo registrar el comprobante: {e}")
            return registrar_comprobante

        btn_upload = tk.Button(frame_contenido, text="Registrar", 
                            command=crear_funcion_registrar_comprobante(tipo, id_animal),
                            bg="#f0f0f0", relief="flat", font=("Arial", 8),
                            width=10)
        btn_upload.pack(side="right", padx=5)

    # Botón Guardar Cambios movido más abajo
    btn_guardar_top = tk.Button(col_derecha, text="Guardar cambios", bg="#f44336", fg="white",
                          font=("Arial", 11, "bold"), padx=10, pady=5,
                          command=guardar_cambios)
    btn_guardar_top.pack(anchor="e", pady=(20, 0))

    # Anotaciones extra
    marco_notas = tk.Frame(marco_principal, bg="white")
    marco_notas.pack(fill="x", pady=(0, 15))
    
    tk.Label(marco_notas, text="Anotaciones extra:", bg="white").pack(anchor="w", padx=5, pady=(5, 0))
    texto_extra = tk.Text(marco_notas, font=("Arial", 10), width=110, height=4, fg="#888888")
    texto_extra.pack(pady=5, fill="x")
    texto_extra.insert("1.0", datos.get("extra", ""))
    
    def clear_placeholder(event):
        if texto_extra.get("1.0", "end-1c") == datos.get("extra", ""):
            texto_extra.delete("1.0", "end")
            texto_extra.config(fg="#000000")
    
    def restore_placeholder(event):
        if not texto_extra.get("1.0", "end-1c").strip():
            texto_extra.insert("1.0", datos.get("extra", ""))
            texto_extra.config(fg="#888888")
    
    texto_extra.bind("<FocusIn>", clear_placeholder)
    texto_extra.bind("<FocusOut>", restore_placeholder)

    # Botones al final (MANTENER POSICIÓN Y FUNCIONALIDAD ORIGINAL)
    frame_botones = tk.Frame(marco_principal, bg="white")
    frame_botones.pack(fill="x", pady=(10, 0))
    
    btn_guardar = tk.Button(frame_botones, text="Guardar cambios", bg="#f44336", fg="white",
                          font=("Arial", 11, "bold"), padx=10, pady=5,
                          command=guardar_cambios)
    btn_guardar.pack(side="right")

    # Botón Cancelar mejorado
    def cancelar_edicion():
        respuesta = messagebox.askyesno("Cancelar edición", 
            "¿Está seguro que desea cerrar sin guardar cambios?")
        if respuesta:
            ventana.destroy()
    
    btn_cancelar = tk.Button(frame_botones, text="Cancelar", bg="#e0e0e0",
                           font=("Arial", 11), padx=10, pady=5,
                           command=cancelar_edicion)
    btn_cancelar.pack(side="right", padx=10)

# Demo:
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    abrir_editar_perro()
    root.mainloop()