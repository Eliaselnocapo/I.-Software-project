import tkinter as tk
from tkinter import messagebox
from backend import usuarios

def abrir_agregar(refrescar_callback):
    ventana = tk.Toplevel()
    ventana.title("Agregar usuario")
    ventana.geometry("400x300")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # ------------------ Botón de regreso (fuera del marco gris) ------------------
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                             bg="#f44336", fg="white", bd=0,
                             command=ventana.destroy)
    btn_regresar.place(x=10, y=10, width=30, height=30)

    # ------------------ Contenedor central gris ------------------
    marco = tk.Frame(ventana, bg="#dcdcdc", padx=20, pady=20)
    marco.place(relx=0.5, rely=0.55, anchor="center")  # desplazado hacia abajo para no chocar con el botón

    # Título rojo dentro del marco
    tk.Label(marco, text="Registro de nuevo usuario", bg="#f44336",
             fg="white", font=("Arial", 11, "bold"), width=30, pady=5).pack(pady=(0, 15))

    # Campo ID
    tk.Label(marco, text="Usuario:", font=("Arial", 10), bg="#dcdcdc").pack(anchor="w")
    entry_usuario = tk.Entry(marco, font=("Arial", 11), justify="center", relief="flat", bd=1)
    entry_usuario.pack(pady=(0, 10), fill="x")

    # Campo Contraseña
    tk.Label(marco, text="Contraseña:", font=("Arial", 10), bg="#dcdcdc").pack(anchor="w")
    entry_pass = tk.Entry(marco, font=("Arial", 11), justify="center", relief="flat", bd=1, show="*")
    entry_pass.pack(pady=(0, 15), fill="x")

    def guardar():
        usuario=entry_usuario.get().strip()
        contrasena = entry_pass.get().strip()

        if not usuario or not contrasena:
            messagebox.showwarning("Atencion", "Llene todos los campos")
            return
        try:
            usuarios.registrar_usuario(usuario,contrasena)
            messagebox.showinfo("Exito", "Usuario agregado correctamente")
            ventana.destroy()
            refrescar_callback()
        except Exception as e:
            messagebox.showerror("Error",f"No se pudo agregar usuario: {e}")

    # Botón Guardar
    btn_guardar = tk.Button(marco, text="Guardar", font=("Arial", 11, "bold"),
                            bg="#f44336", fg="white", bd=0, padx=10, pady=5,
                            command=guardar)
    btn_guardar.pack()


# Ejecutar individualmente (opcional)
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    abrir_agregar(lambda:None)
    root.mainloop()
