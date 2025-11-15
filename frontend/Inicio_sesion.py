import tkinter as tk
from tkinter import messagebox
from tkinter import Canvas

from backend.login import autenticar_usuario
from frontend import Menu_administrador
from frontend import Menu_usuario


def iniciar_sesion():
    user_id = entry_id.get()
    password = entry_pass.get()

    resultado = autenticar_usuario(user_id,password)

    if resultado:
        ventana.destroy()
        if resultado['rol'] == 'admin':
            Menu_administrador.mostrar_menu()
        else:
            Menu_usuario.mostrar_menu()
    else:
        messagebox.showerror("Error", "ID o contraseña incorrectos.")


def iniciar_interfaz():
    global ventana, entry_id, entry_pass

    # Crear ventana
    ventana = tk.Tk()
    ventana.title("Inicio de sesión")
    ventana.geometry("480x250")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Fondo principal
    canvas = Canvas(ventana, bg='#dcdcdc', highlightthickness=0)
    canvas.place(x=10, y=10, width=460, height=230)

    # Encabezado rojo
    encabezado = tk.Frame(canvas, bg='#f44336', height=40)
    encabezado.place(relx=0, rely=0, relwidth=1)
    tk.Label(encabezado, text="ALBERGUE CHICHI", font=("Arial", 12, "bold"),
             bg='#f44336', fg='white').pack(pady=7)

    # Etiquetas e inputs
    tk.Label(canvas, text="ID:", bg='#dcdcdc', font=("Helvetica", 10)).place(x=40, y=60)
    entry_id = tk.Entry(canvas, font=("Helvetica", 11), bd=0, relief='flat', justify='center')
    entry_id.place(x=120, y=60, width=300, height=25)

    tk.Label(canvas, text="Contraseña:", bg='#dcdcdc', font=("Helvetica", 10)).place(x=20, y=100)
    entry_pass = tk.Entry(canvas, font=("Helvetica", 11), bd=0, relief='flat', show="*", justify='center')
    entry_pass.place(x=120, y=100, width=300, height=25)

    # Botón Iniciar
    boton = tk.Button(canvas, text="Iniciar", font=("Arial", 11, "bold"),
                      bg="#f44336", fg="white", bd=0, relief="flat",
                      command=iniciar_sesion)
    boton.place(x=180, y=150, width=100, height=30)

    ventana.mainloop()

# Ejecutar si se abre directamente
if __name__ == "__main__":
    iniciar_interfaz()
