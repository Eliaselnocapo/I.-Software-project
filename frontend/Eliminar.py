import tkinter as tk
from tkinter import messagebox
from backend import usuarios

def abrir_eliminar(id_usuario, refrescar_callback):
    ventana = tk.Toplevel()
    ventana.title("Eliminar usuario")
    ventana.geometry("400x250")
    ventana.configure(bg='white')
    ventana.resizable(False, False)

    # Botón regresar
    btn_regresar = tk.Button(ventana, text="←", font=("Arial", 14, "bold"),
                             bg="#f44336", fg="white", bd=0,
                             command=ventana.destroy)
    btn_regresar.place(x=10, y=10, width=30, height=30)

    # Contenedor gris
    marco = tk.Frame(ventana, bg="#dcdcdc", padx=20, pady=20)
    marco.place(relx=0.5, rely=0.55, anchor="center")

    # Título rojo
    tk.Label(marco, text="Eliminar usuario", bg="#f44336",
             fg="white", font=("Arial", 11, "bold"), width=30, pady=5).pack(pady=(0, 15))

    # Mensaje confirmación
    tk.Label(marco, text=f"¿Seguro que deseas eliminar el usuario\ncon ID: {id_usuario}?", 
             font=("Arial", 12), bg="#dcdcdc").pack(pady=10)

    def confirmar():
        try:
            usuarios.eliminar_usuario(id_usuario)
            messagebox.showinfo("Éxito", "Usuario eliminado correctamente")
            ventana.destroy()
            refrescar_callback()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo eliminar usuario: {e}")

    btn_eliminar = tk.Button(marco, text="Eliminar", font=("Arial", 11, "bold"),
                             bg="#f44336", fg="white", bd=0, padx=10, pady=5,
                             command=confirmar)
    btn_eliminar.pack(pady=5)

    btn_cancelar = tk.Button(marco, text="Cancelar", font=("Arial", 11),
                             command=ventana.destroy)
    btn_cancelar.pack(pady=3)

# Prueba individual
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    abrir_eliminar("3", lambda: print("Refrescando tabla..."))
    root.mainloop()
