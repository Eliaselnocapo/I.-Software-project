import tkinter as tk
from tkinter import messagebox
from backend import usuarios

def abrir_editar(id_usuario, usuario_actual, contrasena_actual, refrescar_callback):
    ventana = tk.Toplevel()
    ventana.title("Editar usuario")
    ventana.geometry("400x300")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Botón regresar
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                             bg="#f44336", fg="white", bd=0,
                             command=ventana.destroy)
    btn_regresar.place(x=10, y=10, width=30, height=30)

    # Marco central gris
    marco = tk.Frame(ventana, bg="#dcdcdc", padx=20, pady=20)
    marco.place(relx=0.5, rely=0.55, anchor="center")

    tk.Label(marco, text="Editar usuario", bg="#f44336",
             fg="white", font=("Arial", 11, "bold"), width=30, pady=5).pack(pady=(0, 15))

    # Campo usuario (precargado)
    tk.Label(marco, text="Usuario:", font=("Arial", 10), bg="#dcdcdc").pack(anchor="w")
    entry_usuario = tk.Entry(marco, font=("Arial", 11), justify="center", relief="flat", bd=1)
    entry_usuario.insert(0, usuario_actual)
    entry_usuario.pack(pady=(0, 10), fill="x")

    # Campo contraseña (vacío, solo la cambias si escribes una nueva)
    tk.Label(marco, text="Nueva contraseña (opcional):", font=("Arial", 10), bg="#dcdcdc").pack(anchor="w")
    entry_pass = tk.Entry(marco, font=("Arial", 11), justify="center", relief="flat", bd=1, show="*")
    entry_pass.pack(pady=(0, 15), fill="x")

    def guardar():
        nuevo_usuario = entry_usuario.get().strip()
        nueva_contrasena = entry_pass.get().strip()

        if not nuevo_usuario:
            messagebox.showwarning("Atención", "El campo usuario no puede estar vacío.")
            return
        try:
            # Solo se cambia la contraseña si se ingresa algo nuevo
            usuarios.editar_usuario(id_usuario, nuevo_usuario, nueva_contrasena if nueva_contrasena else None)
            messagebox.showinfo("Éxito", "Usuario actualizado correctamente")
            ventana.destroy()
            refrescar_callback()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar usuario: {e}")

    btn_guardar = tk.Button(marco, text="Guardar cambios", font=("Arial", 11, "bold"),
                            bg="#f44336", fg="white", bd=0, padx=10, pady=5, command=guardar)
    btn_guardar.pack()

# Prueba individual (opcional)
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    abrir_editar("1", "ejemplo_usuario", "hash123", lambda: print("Refrescando tabla..."))
    root.mainloop()
