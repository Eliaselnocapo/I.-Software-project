from backend.conexion import obtener_conexion

def mapear_peligrosidad_texto(valor_numerico):
    """Convierte un valor numérico de peligrosidad (1-5) a texto"""
    try:
        valor_numerico = int(valor_numerico)
        if valor_numerico == 1:
            return "Bajo"
        elif valor_numerico == 2:
            return "Medio bajo"
        elif valor_numerico == 3:
            return "Medio"
        elif valor_numerico == 4:
            return "Medio Alto"
        elif valor_numerico == 5:
            return "Alto"
        else:
            return "Desconocido"
    except (ValueError, TypeError):
        return "Medio"  # Valor predeterminado si no se puede convertir

def mapear_peligrosidad_numero(texto):
    """Convierte un texto de peligrosidad a valor numérico (1-5)"""
    if texto == "Bajo":
        return 1
    elif texto == "Medio bajo":
        return 2
    elif texto == "Medio":
        return 3
    elif texto == "Medio Alto":
        return 4
    elif texto == "Alto":
        return 5
    else:
        return 3  # Valor predeterminado

def listar_animales(filtro=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        if filtro:
            cursor.callproc('BuscarMascotas', [filtro])
            for result in cursor.stored_results():
                resultados = result.fetchall()
                # Mapear peligrosidad a texto para cada animal
                for animal in resultados:
                    if 'peligrosidad' in animal:
                        animal['peligro'] = mapear_peligrosidad_texto(animal['peligrosidad'])
                return resultados
        else:
            cursor.execute("SELECT * FROM ANIMALES")  # Usando mayúsculas por si acaso
            resultados = cursor.fetchall()
            # Mapear peligrosidad a texto para cada animal
            for animal in resultados:
                if 'peligrosidad' in animal:
                    animal['peligro'] = mapear_peligrosidad_texto(animal['peligrosidad'])
            return resultados
    finally:
        cursor.close()
        conexion.close()

def registrar_animal(nombre, edad, raza, tamano, peso, vacunado, castrado, enfermo, sexo, peligrosidad, anotaciones, imagen=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        # Asegurarnos que los booleanos sean 1/0
        vacunado_int = 1 if vacunado else 0
        castrado_int = 1 if castrado else 0
        enfermo_int = 1 if enfermo else 0
        
        # Convertir peligrosidad a número si es texto
        if isinstance(peligrosidad, str):
            peligrosidad = mapear_peligrosidad_numero(peligrosidad)
            
        cursor.callproc('RegistrarMascota', [
            nombre, edad, raza, tamano, peso, vacunado_int, castrado_int,
            enfermo_int, sexo, peligrosidad, anotaciones, imagen
        ])
        conexion.commit()
    finally:
        cursor.close()
        conexion.close()

def editar_animal(id_animal, nombre, edad, raza, tamano, peso, vacunado, castrado, enfermo, sexo, peligrosidad, anotaciones, imagen=None):
    """
    Actualiza los datos de un animal en la base de datos.
    
    :param id_animal: ID del animal a editar
    :param nombre: Nombre del animal
    :param edad: Edad en años
    :param raza: Raza del animal
    :param tamano: Tamaño (Pequeno, Mediano, Grande)
    :param peso: Peso en kg
    :param vacunado: Booleano indicando si está vacunado
    :param castrado: Booleano indicando si está castrado
    :param enfermo: Booleano indicando si está enfermo
    :param sexo: 'M' para macho, 'H' para hembra
    :param peligrosidad: Nivel de peligrosidad (1-5)
    :param anotaciones: Texto con observaciones
    :param imagen: Ruta a la imagen (opcional)
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    try:
        # Convertir valores booleanos a 1/0 si es necesario
        vacunado_int = 1 if vacunado else 0
        castrado_int = 1 if castrado else 0
        enfermo_int = 1 if enfermo else 0
        
        # Asegurarnos que la peligrosidad es un número
        if isinstance(peligrosidad, str):
            peligrosidad = mapear_peligrosidad_numero(peligrosidad)
        
        cursor.callproc('EditarMascota', [
            id_animal, nombre, edad, raza, tamano, peso, vacunado_int, castrado_int,
            enfermo_int, sexo, peligrosidad, anotaciones, imagen
        ])
        conexion.commit()
        
        # Mensaje de éxito en la consola
        print(f"Animal {id_animal} actualizado correctamente")
        
    except Exception as e:
        print(f"Error en editar_animal: {e}")
        raise
    finally:
        cursor.close()
        conexion.close()

def eliminar_animal(id_animal):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.callproc('EliminarMascota', [id_animal])
        conexion.commit()
    finally:
        cursor.close()
        conexion.close()
        
def obtener_animal_por_id(id_animal):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        # Cambiamos a mayúsculas si es necesario según tu base de datos
        cursor.execute("SELECT * FROM ANIMALES WHERE id = %s", (id_animal,))
        resultado = cursor.fetchone()
        
        # Si tenemos resultados, mapear el nivel de peligrosidad a texto
        if resultado and 'peligrosidad' in resultado:
            resultado['peligro'] = mapear_peligrosidad_texto(resultado['peligrosidad'])
            
        return resultado
    finally:
        cursor.close()
        conexion.close()

def registrar_vacuna(id_animal, tipo, fecha):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.callproc('RegistrarVacuna', [id_animal, tipo, fecha])
        conexion.commit()
    finally:
        cursor.close()
        conexion.close()

def obtener_ultimo_id_animal():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT MAX(id) FROM ANIMALES")
        result = cursor.fetchone()
        return result[0] if result else None
    finally:
        cursor.close()
        conexion.close()
        
def obtener_vacunas_de_animal(id_animal):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute("SELECT tipo, fecha_aplicacion FROM Vacunas WHERE id_animal = %s", (id_animal,))
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()

def registrar_adopcion(id_animal, fecha_adopcion, adoptante_nombre):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.callproc('RegistrarAdopcion', [id_animal, fecha_adopcion, adoptante_nombre])
        conexion.commit()
    except Exception as e:
        print("Error al registrar adopción:", e)
        import tkinter.messagebox as mbox
        mbox.showerror("Error SQL", f"{e}")
    finally:
        cursor.close()
        conexion.close()

def registrar_eutanasia(id_animal, fecha_eutanasia, motivo):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.callproc('RegistrarEutanasia', [id_animal, fecha_eutanasia, motivo])
        conexion.commit()
    except Exception as e:
        print("Error al registrar eutanasia:", e)
        import tkinter.messagebox as mbox
        mbox.showerror("Error SQL", f"{e}")
    finally:
        cursor.close()
        conexion.close()

def registrar_comprobante_vacuna(id_animal, tipo_vacuna):
    """
    Registra un comprobante de vacuna usando la tabla Historial_Medico
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        # Crear una anotación para el historial médico
        anotacion = f"Comprobante registrado: Vacuna de {tipo_vacuna}"
        
        # Usar el procedimiento almacenado RegistrarHistorialMedico que ya existe
        cursor.callproc('RegistrarHistorialMedico', [id_animal, anotacion])
        conexion.commit()
        
        return True
    except Exception as e:
        print(f"Error al registrar comprobante: {e}")
        return False
    finally:
        cursor.close()
        conexion.close()

def listar_catalogo():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute("SELECT id, nombre, raza, tamano, imagen FROM Animales WHERE estatus = 'Disponible'")
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()
def actualizar_imagen_animal(id_animal, ruta_imagen):
    """
    Actualiza solo la imagen de un animal en la base de datos.
    
    :param id_animal: ID del animal
    :param ruta_imagen: Ruta a la imagen
    :return: True si se actualizó correctamente, False en caso contrario
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("UPDATE Animales SET imagen = %s WHERE id = %s", (ruta_imagen, id_animal))
        conexion.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Error al actualizar imagen: {e}")
        return False
    finally:
        cursor.close()
        conexion.close()

def obtener_imagen_animal(id_animal):
    """
    Obtiene la ruta de la imagen de un animal.
    
    :param id_animal: ID del animal
    :return: Ruta de la imagen o None si no tiene
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT imagen FROM Animales WHERE id = %s", (id_animal,))
        resultado = cursor.fetchone()
        return resultado[0] if resultado else None
    except Exception as e:
        print(f"Error al obtener imagen: {e}")
        return None
    finally:
        cursor.close()
        conexion.close()