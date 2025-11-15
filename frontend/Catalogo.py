import tkinter as tk
from tkinter import messagebox
from backend import animales
from backend.fotos import obtener_ruta_completa_imagen, mostrar_imagen_en_canvas
from PIL import Image, ImageTk
import os

def mostrar_catalogo(ventana_anterior=None):
    if ventana_anterior:
        ventana_anterior.withdraw()
        
    ventana = tk.Toplevel()
    ventana.title("Catálogo de Perros")
    ventana.geometry("1000x600")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Botón regresar
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                            bg="#f44336", fg="white", bd=0,
                            command=lambda: (ventana.destroy(), ventana_anterior.deiconify() if ventana_anterior else None))
    btn_regresar.place(x=30, y=10, width=30, height=30)

    # Marco principal
    marco = tk.Frame(ventana, bg="#d9d9d9")
    marco.place(x=70, y=50, width=860, height=500)

    tk.Label(marco, text="Catálogo", bg="#f44336", fg="white",
             font=("Arial", 18, "bold")).pack(fill="x", pady=(0, 10))

    canvas = tk.Canvas(marco, bg="#d9d9d9")
    scrollbar = tk.Scrollbar(marco, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg="#d9d9d9")

    scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Obtener perros del catálogo
    perros = animales.listar_catalogo()
    print(f"🔍 DEBUG CATÁLOGO: Encontrados {len(perros)} perros")
    
    # Diccionario para mantener referencias a las imágenes
    imagenes = {}
    
    def confirmar_adopcion(id_animal, nombre_animal):
        ventana_confirmar = tk.Toplevel()
        ventana_confirmar.title("Confirmar Adopción")
        ventana_confirmar.geometry("300x200")
        ventana_confirmar.configure(bg="#d9d9d9")
        ventana_confirmar.resizable(False, False)

        tk.Label(ventana_confirmar, text=f"Adoptar a {nombre_animal}", bg="#d9d9d9", font=("Arial", 16)).pack(pady=10)

        def realizar_adopcion():
            # Aquí puedes implementar el registro de adopción
            # Por ejemplo, abrir una ventana para ingresar datos del adoptante
            from tkinter import simpledialog
            import datetime
            
            adoptante = simpledialog.askstring("Adopción", "Nombre del adoptante:")
            if adoptante:
                fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d")
                try:
                    animales.registrar_adopcion(id_animal, fecha_actual, adoptante)
                    messagebox.showinfo("¡Adoptado!", f"¡Felicidades! {nombre_animal} ha sido adoptado por {adoptante}")
                    ventana_confirmar.destroy()
                    # Refrescar el catálogo
                    ventana.destroy()
                    mostrar_catalogo(ventana_anterior)
                except Exception as e:
                    messagebox.showerror("Error", f"No se pudo registrar la adopción: {e}")
            else:
                messagebox.showinfo("Cancelado", "Adopción cancelada")

        btn_adoptar = tk.Button(
            ventana_confirmar, text="Confirmar adopción", bg="#f44336", fg="white",
            font=("Arial", 14), width=15, height=2,
            command=realizar_adopcion
        )
        btn_adoptar.pack(pady=10)

        btn_cerrar = tk.Button(
            ventana_confirmar, text="X", bg="#f44336", fg="white",
            font=("Arial", 10, "bold"), command=ventana_confirmar.destroy
        )
        btn_cerrar.place(x=260, y=10, width=25, height=25)

    # Crear tarjetas de perro (3 por fila)
    for i, perro in enumerate(perros):
        id_animal = perro["id"]
        nombre = perro["nombre"]
        raza = perro["raza"]
        tamano = perro["tamano"]
        imagen_ruta = perro.get("imagen", None)
        
        print(f"🔍 DEBUG PERRO {i+1}: ID={id_animal}, Nombre={nombre}, Imagen BD={imagen_ruta}")

        frame_perro = tk.Frame(scroll_frame, bg="white", bd=2, relief="groove", padx=10, pady=10)
        row = i // 3
        col = i % 3
        frame_perro.grid(row=row, column=col, padx=20, pady=20)

        # Canvas para la imagen (CAMBIO: fondo blanco para ver mejor)
        foto_canvas = tk.Canvas(frame_perro, width=150, height=150, bg="white", highlightthickness=1, highlightbackground="gray")
        foto_canvas.pack()
        
        # Obtener ruta completa de la imagen
        if imagen_ruta:
            ruta_completa = obtener_ruta_completa_imagen(imagen_ruta)
            print(f"🔍 DEBUG RUTA: {imagen_ruta} -> {ruta_completa}")
            
            # Si la ruta en BD ya es completa, usarla directamente
            if not ruta_completa and os.path.isabs(imagen_ruta):
                ruta_completa = imagen_ruta
                print(f"🔍 DEBUG: Usando ruta BD directa: {ruta_completa}")
        else:
            ruta_completa = None
            print(f"❌ DEBUG: No hay imagen para {nombre}")
        
        # VERSIÓN MEJORADA: Cargar imagen si existe
        if ruta_completa and os.path.exists(ruta_completa):
            try:
                print(f"✅ DEBUG: Cargando imagen: {ruta_completa}")
                
                # Cargar imagen
                imagen = Image.open(ruta_completa)
                
                # Mantener proporción y redimensionar
                imagen.thumbnail((150, 150), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(imagen)
                
                # Guardar referencia para evitar que el recolector de basura la elimine
                imagenes[f"imagen_{i}"] = photo
                
                # Limpiar canvas completamente y mostrar imagen
                foto_canvas.delete("all")
                foto_canvas.create_image(75, 75, image=photo)
                
                # Referencia adicional en el canvas
                foto_canvas.image = photo
                
                print(f"✅ DEBUG: Imagen mostrada correctamente para {nombre}")
                
            except Exception as e:
                print(f"❌ ERROR al cargar imagen {ruta_completa}: {e}")
                foto_canvas.delete("all")
                foto_canvas.create_rectangle(5, 5, 145, 145, fill="#ffcccc", outline="red")
                foto_canvas.create_text(75, 75, text="Error al\ncargar imagen", fill="red", font=("Arial", 10))
        else:
            # Sin imagen, mostrar placeholder
            print(f"❌ DEBUG: Imagen no encontrada para {nombre}: {ruta_completa}")
            foto_canvas.delete("all")
            foto_canvas.create_rectangle(5, 5, 145, 145, fill="#f0f0f0", outline="#cccccc")
            foto_canvas.create_text(75, 75, text="Sin imagen", fill="#666666", font=("Arial", 10))

        tk.Label(frame_perro, text=nombre, bg="white", font=("Arial", 12, "bold")).pack(pady=5)
        tk.Label(frame_perro, text=f"Raza: {raza}", bg="white").pack()
        tk.Label(frame_perro, text=f"Tamaño: {tamano}", bg="white").pack()
        tk.Button(frame_perro, text="Adoptar", bg="lime", fg="black", font=("Arial", 10, "bold"),
                command=lambda id=id_animal, nom=nombre: confirmar_adopcion(id, nom)).pack(pady=5)

# Para ejecutar como archivo principal
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    mostrar_catalogo(root)
    root.mainloop()