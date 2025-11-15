import tkinter as tk
from tkinter import ttk, messagebox
from frontend import Agregar
from frontend import Eliminar
from frontend import Editar
from backend import usuarios


def mostrar_trabajadores(ventana_anterior=None):
    if ventana_anterior:
        ventana_anterior.destroy()

    ventana = tk.Tk()
    ventana.title("Gestión de Trabajadores")
    ventana.geometry("900x550")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    seleccion_actual = {"id": None, "contrasena": None}

    # --------- Botón regresar -------------
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                             bg="#f44336", fg="white", bd=0,
                             command=lambda: regresar_al_menu(ventana))
    btn_regresar.place(x=30, y=10, width=30, height=30)

    # --------- Botones superiores -------------
    frame_botones = tk.Frame(ventana, bg='white')
    frame_botones.pack(pady=10)

    def abrir_eliminar_si_seleccionado():
        if seleccion_actual["id"] is None:
            messagebox.showwarning("Atención", "Primero selecciona un trabajador.")
        else:
            Eliminar.abrir_eliminar(seleccion_actual["id"], cargar_usuarios)

    def abrir_editar_si_seleccionado():
        if seleccion_actual["id"] is None:
            messagebox.showwarning("Atención", "Primero selecciona un trabajador.")
        else:
            Editar.abrir_editar(seleccion_actual["id"], seleccion_actual["usuario"], seleccion_actual["contrasena"], cargar_usuarios)

    def cargar_usuarios():
        for item in tabla.get_children():
            tabla.delete(item)
        try:
            usuarios_list = usuarios.listar_usuarios()
            for u in usuarios_list:
                tabla.insert("", "end", values=(u['id'], u['usuario'], u['contrasena']))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar usuarios: {e}")
            
    botones_funciones = {
        "Agregar": lambda: Agregar.abrir_agregar(cargar_usuarios),
        "Baja": abrir_eliminar_si_seleccionado,
        "Editar": abrir_editar_si_seleccionado
    }

    for texto in ["Agregar", "Baja", "Editar"]:
        contenedor = tk.Frame(frame_botones, bg='white')
        contenedor.pack(side="left", padx=50)

        boton = tk.Button(contenedor, text=texto, font=("Arial", 12, "bold"),
                          width=10, height=4, relief="solid", bg='white',
                          command=botones_funciones[texto])
        boton.pack()
        tk.Label(contenedor, text=texto, font=("Arial", 10), bg='white').pack(pady=5)

    # --------- Búsqueda -----------------
    frame_busqueda = tk.Frame(ventana, bg='white')
    frame_busqueda.pack(pady=15)

    tk.Label(frame_busqueda, text="Buscar", font=("Arial", 10, "bold"),
             bg="#f44336", fg="white", width=8, height=2).pack(side="left")

    marco_busqueda = tk.Frame(frame_busqueda, bg="#f44336", padx=5, pady=8)
    marco_busqueda.pack(side="left")

    filtro = ttk.Combobox(marco_busqueda, values=["Seleccionar", "ID", "CONTRASEÑA"],
                          width=15, font=("Arial", 10))
    filtro.current(0)
    filtro.pack(side="left", padx=2)

    entrada_busqueda = tk.Entry(marco_busqueda, font=("Arial", 10), width=30, bd=0)
    entrada_busqueda.insert(0, "Escribe aquí")
    entrada_busqueda.pack(side="left", padx=2)

    # --------- Tabla ----------------------
    frame_tabla = tk.Frame(ventana, bg="#bfbfbf", padx=2, pady=2)
    frame_tabla.pack(pady=10)

    estilo = ttk.Style()
    estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"),
                     background="#bfbfbf", foreground="black")
    estilo.configure("Treeview", font=("Arial", 10), rowheight=25)

    tabla = ttk.Treeview(frame_tabla, columns=("id","usuario", "contrasena"), show="headings", height=10)
    tabla.heading("id", text="ID")
    tabla.heading("usuario", text="USUARIO")
    tabla.heading("contrasena", text="CONTRASEÑA")
    tabla.column("id", anchor="center", width=100)
    tabla.column("usuario", anchor="center", width=180)
    tabla.column("contrasena", anchor="center", width=300)
    tabla.pack()

    # Evento de selección
    def seleccionar_usuario(event):
        item = tabla.focus()
        if item:
            valores = tabla.item(item, 'values')
            seleccion_actual["id"] = valores[0]
            seleccion_actual["usuario"] = valores[1]
            seleccion_actual["contrasena"] = valores[2]

    tabla.bind("<<TreeviewSelect>>", seleccionar_usuario)

    cargar_usuarios()
    ventana.mainloop()

# --------- Regresar al menú administrador ----------
def regresar_al_menu(ventana_actual):
    ventana_actual.destroy()
    from frontend import Menu_administrador
    Menu_administrador.mostrar_menu()

# Ejecutar si se llama directamente
if __name__ == "__main__":
    mostrar_trabajadores()
