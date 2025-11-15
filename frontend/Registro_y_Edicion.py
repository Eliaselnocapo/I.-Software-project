import tkinter as tk
from tkinter import ttk, messagebox
from frontend import Agregar_Perro
from frontend import Editar_Perro
from frontend import Baja
from frontend import Ver
from backend import animales

def mostrar_registro(ventana_anterior=None):
    if ventana_anterior:
        ventana_anterior.withdraw()

    ventana = tk.Tk()
    ventana.title("Registro y Edición")
    ventana.geometry("1100x600")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    seleccion_actual = {"id": None, "datos": None}

    # Botón de regreso que vuelve a ventana anterior
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                            bg="#f44336", fg="white", bd=0,
                            command=lambda: (ventana.destroy(), ventana_anterior.deiconify() if ventana_anterior else None))
    btn_regresar.place(x=30, y=10, width=30, height=30)

    marco_contenido = tk.Frame(ventana, bg="white", padx=10, pady=10)
    marco_contenido.place(x=70, y=50, width=960, height=520)

    frame_botones = tk.Frame(marco_contenido, bg='white')
    frame_botones.pack(pady=10)

    for texto in ["Agregar", "Baja", "Editar", "Ver"]:
        contenedor = tk.Frame(frame_botones, bg='white')
        contenedor.pack(side="left", padx=35)

        if texto == "Agregar":
            comando = lambda: Agregar_Perro.abrir_agregar_perro(cargar_animales)
        elif texto == "Baja":
            def abrir_baja():
                if seleccion_actual["datos"] is None:
                    messagebox.showwarning("Advertencia", "Selecciona un registro primero.")
                else:
                     Baja.realizar_baja(seleccion_actual["id"], cargar_animales)
            comando = abrir_baja
        elif texto == "Editar":
            def abrir_editar():
                if seleccion_actual["datos"] is None:
                    messagebox.showwarning("Advertencia", "Selecciona un registro primero.")
                else:
                     Editar_Perro.abrir_editar_perro(seleccion_actual["datos"],cargar_animales)
            comando = abrir_editar
        elif texto == "Ver":
            def abrir_ver():
                if seleccion_actual["datos"] is None:
                    messagebox.showwarning("Advertencia", "Selecciona un registro primero.")
                else:
                    Ver.mostrar_ver(seleccion_actual["id"], ventana)
            comando = abrir_ver



        else:
            comando = None

        boton = tk.Button(contenedor, text=texto, font=("Arial", 12, "bold"),
                          width=10, height=4, relief="solid", bg='white',
                          command=comando)
        boton.pack()
        tk.Label(contenedor, text=texto, font=("Arial", 10), bg='white').pack(pady=5)

    frame_busqueda = tk.Frame(marco_contenido, bg='white')
    frame_busqueda.pack(pady=5)

    tk.Label(frame_busqueda, text="Buscar", font=("Arial", 10, "bold"),
             bg="#f44336", fg="white", width=8, height=2).pack(side="left")

    marco_busqueda = tk.Frame(frame_busqueda, bg="#f44336", padx=5, pady=8)
    marco_busqueda.pack(side="left")

    filtro = ttk.Combobox(marco_busqueda, values=[
        "Seleccionar", "ID", "Nombre", "Raza", "Tamaño", "Vacunado", "Sexo", "Estatus"],
        width=15, font=("Arial", 10))
    filtro.current(0)
    filtro.pack(side="left", padx=2)

    entrada_busqueda = tk.Entry(marco_busqueda, font=("Arial", 10), width=30, bd=0)
    entrada_busqueda.insert(0, "Escribe aquí")
    entrada_busqueda.pack(side="left", padx=2)

    frame_tabla = tk.Frame(marco_contenido, bg="#bfbfbf", padx=2, pady=2)
    frame_tabla.pack(pady=15)

    estilo = ttk.Style()
    estilo.configure("Treeview.Heading", font=("Arial", 9, "bold"),
                     background="#bfbfbf", foreground="black")
    estilo.configure("Treeview", font=("Arial", 10), rowheight=25)

    columnas = ("id", "nombre", "edad", "raza", "tamano", "vacunado", "sexo", "estatus")
    headers = ["ID", "NOMBRE", "EDAD", "RAZA", "TAMAÑO", "VACUNADO (SI/NO)", "MACHO O HEMBRA", "ESTATUS"]

    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=10)
    for col, head in zip(columnas, headers):
        tabla.heading(col, text=head)
        tabla.column(col, anchor="center", width=110)

    def cargar_animales():
        # Limpia la tabla
        for item in tabla.get_children():
            tabla.delete(item)
        # Trae los datos de la BD
        lista = animales.listar_animales()
        for a in lista:
            # Solo mostrar los animales con estatus "Disponible"
            if a["estatus"] == "Disponible" or "Reingresado":
                tabla.insert("", "end", values=(
                    a["id"],
                    a["nombre"],
                    a["edad"],
                    a["raza"],
                    a["tamano"],
                    "Sí" if a["vacunado"] else "No",
                    "Macho" if a["sexo"]=="M" else "Hembra",
                    a["estatus"]
                ))

    tabla.pack()
    cargar_animales()



    def seleccionar_registro(event):
        item = tabla.focus()
        if item:
            valores = tabla.item(item, 'values')
            seleccion_actual["id"] = valores[0]
            seleccion_actual["datos"] = {
                "id": valores[0],
                "nombre": valores[1],
                "edad": valores[2],
                "raza": valores[3],
                "tamano": valores[4],
                "vacunado": valores[5],
                "sexo": valores[6],
                "estatus": valores[7],
            }

    tabla.bind("<<TreeviewSelect>>", seleccionar_registro)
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

# Test opcional
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    mostrar_registro(root)
    root.mainloop()
