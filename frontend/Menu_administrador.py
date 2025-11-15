import tkinter as tk
from frontend import Inicio_sesion  # Para volver a iniciar seson
from frontend import Trabajadores 
from frontend import Historial_adoptados
from frontend import Registro_y_Edicion
from frontend import Catalogo



def mostrar_menu():
    ventana = tk.Tk()
    ventana.title("Menú Administrador")
    ventana.geometry("500x470")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Simulación del cupo
    cupo = 63  

    # Determinar color y mensaje según el cupo
    if cupo < 80:
        color = 'lightgreen'
        mensaje = ""
    elif 80 <= cupo < 90:
        color = 'yellow'
        mensaje = "Regula la recolección de perros"
    elif 90 <= cupo < 100:
        color = 'orange'
        mensaje = "Pocos cupos disponibles"
    elif cupo == 100:
        color = 'red'
        mensaje = "No adoptar, no hay cupo disponible"

    # Encabezado
    encabezado = tk.Frame(ventana, bg='#f44336', height=60)
    encabezado.pack(fill='x')
    tk.Label(encabezado, text="ALBERGUE CHICHI", font=("Arial", 20, "bold"),
             bg='#f44336', fg='white').pack(pady=10)

    # Espacio
    tk.Label(ventana, bg='white').pack(pady=10)

    # Botones principales
    def crear_boton(texto, command=None):
        return tk.Button(ventana, text=texto, font=("Arial", 13, "bold"),
                        bg='#dcdcdc', fg='black', bd=0, relief='flat',
                        height=2, width=25, command=command)




    crear_boton("Registro y edición", command=lambda: Registro_y_Edicion.mostrar_registro(ventana)).pack(pady=5)
    crear_boton("Catálogo", command=lambda: Catalogo.mostrar_catalogo(ventana)).pack(pady=5)
    crear_boton("Adoptados", command=lambda: Historial_adoptados.mostrar_historial(ventana)).pack(pady=10)
    crear_boton("Trabajadores", command=lambda: Trabajadores.mostrar_trabajadores(ventana)).pack(pady=5)


    # Cuadro de cupo dinámico
    cuadro = tk.Frame(ventana, bg=color, padx=10, pady=10)
    cuadro.pack(pady=15)

    tk.Label(cuadro, text=f"{cupo}/100", font=("Arial", 12, "bold"),
             bg=color, fg='black').pack()

    if mensaje:
        tk.Label(cuadro, text=mensaje, font=("Arial", 10),
                 bg=color, fg='black').pack()

    # Botón cerrar sesión (parte inferior derecha)
    btn_cerrar = tk.Button(ventana, text="Cerrar sesión", font=("Arial", 10, "bold"),
                           bg="#f44336", fg="white", bd=0, relief="flat",
                           command=lambda: cerrar_sesion(ventana))
    btn_cerrar.place(x=380, y=430, width=100, height=30)

    ventana.mainloop()

def cerrar_sesion(ventana_actual):
    ventana_actual.destroy()
    Inicio_sesion.iniciar_interfaz()

    

# Ejecutar si se llama directamente
if __name__ == "__main__":
    mostrar_menu()
