# frontend/Historial_adoptados.py (Adaptado para proceso de reingreso)

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from backend import adoptados
from frontend import reingresar_perro  # Importamos el nuevo módulo

def mostrar_historial(ventana_anterior=None):
    if ventana_anterior:
        ventana_anterior.withdraw()

    ventana = tk.Toplevel()
    ventana.title("Historial de animales adoptados")
    ventana.geometry("900x550")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    seleccion_actual = {"id": None}

    # Botón regresar
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                             bg="#f44336", fg="white", bd=0,
                             command=lambda: (ventana.destroy(), ventana_anterior.deiconify() if ventana_anterior else None))
    btn_regresar.place(x=30, y=10, width=30, height=30)

    # Encabezado
    encabezado = tk.Label(ventana, text="Historial de animales adoptados",
                          bg="#f44336", fg="white", font=("Arial", 16, "bold"),
                          width=100, pady=10)
    encabezado.pack(pady=(50, 10))

    # Busqueda
    frame_busqueda = tk.Frame(ventana, bg='white')
    frame_busqueda.pack(pady=5)

    tk.Label(frame_busqueda, text="Buscar", font=("Arial", 10, "bold"),
             bg="#f44336", fg="white", width=8, height=2).pack(side="left")

    marco_busqueda = tk.Frame(frame_busqueda, bg="#f44336", padx=5, pady=8)
    marco_busqueda.pack(side="left")

    filtro = ttk.Combobox(marco_busqueda, values=["Seleccionar", "ID", "Nombre", "Raza"],
                          width=15, font=("Arial", 10))
    filtro.current(0)
    filtro.pack(side="left", padx=2)

    entrada_busqueda = tk.Entry(marco_busqueda, font=("Arial", 10), width=30, bd=0)
    entrada_busqueda.insert(0, "Escribe aquí")
    entrada_busqueda.pack(side="left", padx=2)
    
    # Configurar comportamiento de placeholder para entrada_busqueda
    def on_entry_click(event):
        if entrada_busqueda.get() == "Escribe aquí":
            entrada_busqueda.delete(0, "end")
            entrada_busqueda.configure(fg="black")
            
    def on_focus_out(event):
        if entrada_busqueda.get() == "":
            entrada_busqueda.insert(0, "Escribe aquí")
            entrada_busqueda.configure(fg="grey")
            
    entrada_busqueda.bind("<FocusIn>", on_entry_click)
    entrada_busqueda.bind("<FocusOut>", on_focus_out)
    entrada_busqueda.configure(fg="grey")
    
    # Botón de búsqueda
    def realizar_busqueda():
        criterio = filtro.get()
        if criterio == "Seleccionar":
            messagebox.showinfo("Información", "Selecciona un criterio de búsqueda.")
            return
            
        texto = entrada_busqueda.get()
        if texto == "Escribe aquí" or not texto:
            messagebox.showinfo("Información", "Ingresa un texto para buscar.")
            return
            
        # Realizar búsqueda usando el backend
        resultados = adoptados.buscar_adoptados(criterio, texto)
        
        # Actualizar tabla con resultados
        for item in tabla.get_children():
            tabla.delete(item)
            
        for a in resultados:
            fecha_str = a["fecha_adopcion"].strftime("%d/%m/%Y") if a["fecha_adopcion"] else ""
            tabla.insert("", "end", values=(
                a["id"],
                a["nombre"],
                a["raza"],
                fecha_str,
                a["adoptante_nombre"] or "---"
            ))
            
        if not resultados:
            messagebox.showinfo("Búsqueda", "No se encontraron resultados.")
    
    btn_buscar = tk.Button(marco_busqueda, text="Buscar", bg="#e0e0e0", 
                          font=("Arial", 10), padx=5, command=realizar_busqueda)
    btn_buscar.pack(side="left", padx=5)

    # Cargar datos de animales adoptados
    def cargar_adoptados():
        # Limpiar tabla
        for item in tabla.get_children():
            tabla.delete(item)
            
        # Obtener datos
        adoptados_lista = adoptados.listar_animales_adoptados()
        for a in adoptados_lista:
            # Formatear fecha para mostrar (viene como objeto date)
            fecha_str = a["fecha_adopcion"].strftime("%d/%m/%Y") if a["fecha_adopcion"] else ""
            
            tabla.insert("", "end", values=(
                a["id"],
                a["nombre"],
                a["raza"],
                fecha_str,
                a["adoptante_nombre"] or "---"
            ))
        
        # Si no hay registros
        if not adoptados_lista:
            messagebox.showinfo("Información", "No hay animales adoptados registrados.")
            
        # Reset selección
        seleccion_actual["id"] = None
        btn_reingreso.config(state="disabled")

    # Botón Reingreso - MODIFICADO para el nuevo proceso
    def realizar_reingreso():
        if seleccion_actual["id"] is None:
            messagebox.showwarning("Advertencia", "Selecciona un animal primero.")
            return
            
        try:
            # Obtener detalles del animal para confirmar
            detalles = adoptados.obtener_detalles_adopcion(seleccion_actual["id"])
            if not detalles:
                messagebox.showerror("Error", "No se pudo obtener información del animal.")
                return
                
            # Pedir confirmación
            confirmar = messagebox.askyesno(
                "Confirmar reingreso", 
                f"¿Estás seguro de registrar el reingreso de {detalles['nombre']}?\n"
                f"Este animal fue adoptado el {detalles['fecha_adopcion']} por {detalles['adoptante_nombre'] or 'Adoptante sin nombre'}."
            )
            
            if confirmar:
                # Pedir motivo del reingreso
                motivo = simpledialog.askstring("Motivo", "Motivo del reingreso (opcional):")
                
                # 1. Registrar reingreso en la base de datos (solo cambia el estatus)
                resultado = adoptados.registrar_reingreso(seleccion_actual["id"], motivo or "")
                
                if resultado:
                    # 2. Obtener la información mínima del animal (ID y nombre)
                    animal_info = adoptados.obtener_animal_reingreso(seleccion_actual["id"])
                    
                    if animal_info:
                        # 3. Abrir la ventana de reingreso para completar datos
                        ventana.withdraw()  # Ocultar ventana actual
                        
                        # Función para actualizar y mostrar de nuevo esta ventana
                        def reingreso_completado():
                            ventana.deiconify()  # Mostrar esta ventana de nuevo
                            cargar_adoptados()   # Recargar datos
                        
                        # Abrir la ventana para completar datos
                        reingresar_perro.abrir_reingresar_perro(
                            animal_info["id"], 
                            animal_info["nombre"],
                            reingreso_completado  # Callback cuando se complete
                        )
                    else:
                        messagebox.showerror("Error", "No se pudo obtener información del animal.")
                        ventana.deiconify()
                else:
                    messagebox.showerror("Error", "No se pudo registrar el reingreso.")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    btn_reingreso = tk.Button(ventana, text="Reingreso", font=("Arial", 11, "bold"),
                              bg="black", fg="white", bd=0, padx=15, pady=5,
                              state="disabled", command=realizar_reingreso)
    btn_reingreso.pack(pady=10)

    # Tabla
    frame_tabla = tk.Frame(ventana, bg="#bfbfbf", padx=2, pady=2)
    frame_tabla.pack(pady=10)

    estilo = ttk.Style()
    estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"),
                     background="#bfbfbf", foreground="black")
    estilo.configure("Treeview", font=("Arial", 10), rowheight=25)

    tabla = ttk.Treeview(frame_tabla, columns=("id", "nombre", "raza", "fecha", "adoptante"), show="headings", height=10)
    tabla.heading("id", text="ID")
    tabla.heading("nombre", text="NOMBRE")
    tabla.heading("raza", text="RAZA")
    tabla.heading("fecha", text="FECHA ADOPCIÓN")
    tabla.heading("adoptante", text="ADOPTANTE")

    tabla.column("id", anchor="center", width=80)
    tabla.column("nombre", anchor="center", width=200)
    tabla.column("raza", anchor="center", width=200)
    tabla.column("fecha", anchor="center", width=150)
    tabla.column("adoptante", anchor="center", width=250)

    # Añadir scrollbar
    scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
    tabla.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    
    tabla.pack(side="left")

    # Evento de selección
    def seleccionar_adoptado(event):
        item = tabla.focus()
        if item:
            valores = tabla.item(item, 'values')
            seleccion_actual["id"] = valores[0]
            btn_reingreso.config(state="normal")

    tabla.bind("<<TreeviewSelect>>", seleccionar_adoptado)
    
    # Cargar datos iniciales
    cargar_adoptados()

    ventana.mainloop()

# Regreso al menú
def regresar_al_menu(ventana_actual):
    ventana_actual.destroy()
    try:
        import Menu_administrador
        Menu_administrador.mostrar_menu()
    except:
        import Menu_usuario
        Menu_usuario.mostrar_menu()

# Ejecutar individualmente
if __name__ == "__main__":
    mostrar_historial()