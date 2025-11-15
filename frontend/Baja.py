import tkinter as tk
from tkinter import messagebox, simpledialog
from backend import animales
from datetime import date

def realizar_baja(id_animal, refrescar_tabla=None):
    from datetime import date

    def accion_eutanasia():
        motivo = simpledialog.askstring("Motivo", "Motivo de la eutanasia:")
        if not motivo:
            messagebox.showwarning("Advertencia", "Debes indicar el motivo.")
            return
        confirm = messagebox.askyesno("Confirmar eutanasia", "¿Seguro que quieres realizar la eutanasia?")
        if confirm:
            try:
                # Llamamos a la función del backend
                animales.registrar_eutanasia(id_animal, date.today(), motivo)
                messagebox.showinfo("Eutanasia registrada", "La eutanasia fue registrada correctamente.")
                ventana.destroy()
                if refrescar_tabla:
                    refrescar_tabla()
            except Exception as e:
                # Manejo de errores mejorado
                print(f"Error al registrar eutanasia: {e}")
                messagebox.showerror("Error", f"No se pudo registrar la eutanasia: {e}")

    def accion_adopcion():
        try:
            adoptante = simpledialog.askstring("Adopción", "Nombre del adoptante (puede dejarse en blanco):")
            # Registramos la adopción
            animales.registrar_adopcion(id_animal, date.today(), adoptante or "")
            messagebox.showinfo("Adopción registrada", "La mascota fue dada en adopción.")
            ventana.destroy()
            if refrescar_tabla:
                refrescar_tabla()
        except Exception as e:
            # Manejo de errores mejorado
            print(f"Error al registrar adopción: {e}")
            messagebox.showerror("Error", f"No se pudo registrar la adopción: {e}")

    ventana = tk.Toplevel()
    ventana.title("Baja de mascota")
    ventana.geometry("300x180")
    ventana.resizable(False, False)

    # Obtener información del animal para mostrar
    try:
        animal = animales.obtener_animal_por_id(id_animal)
        nombre_animal = animal.get('nombre', 'animal')
        # Mostrar nombre del animal en el título de la ventana
        ventana.title(f"Baja de {nombre_animal}")
    except Exception as e:
        # Si hay error, seguir con el título genérico
        print(f"No se pudo obtener info del animal: {e}")

    tk.Label(ventana, text="¿Motivo de baja?", font=("Arial", 13, "bold")).pack(pady=20)
    btn_eutanasia = tk.Button(ventana, text="Eutanasia", bg="#f44336", fg="white", width=15, font=("Arial", 11),
                              command=accion_eutanasia)
    btn_adopcion = tk.Button(ventana, text="Adopción", bg="#4CAF50", fg="white", width=15, font=("Arial", 11),
                             command=accion_adopcion)
    btn_eutanasia.pack(pady=8)
    btn_adopcion.pack()

    ventana.mainloop()