from backend.conexion import obtener_conexion
from datetime import date

def listar_animales_adoptados():
    """
    Obtiene la lista de animales adoptados usando la vista VistaAdoptados
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM VistaAdoptados")
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()

def registrar_reingreso(id_animal, motivo=""):
    """
    Registra el reingreso de un animal previamente adoptado
    Actualiza solo su estatus a "Disponible"
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        # 1. Registrar en tabla Reingresos
        cursor.callproc('ReingresarMascota', [id_animal, date.today(), motivo])
        
        # 2. Actualizar estatus a Disponible - SOLO cambia el estatus
        cursor.execute("""
            UPDATE Animales 
            SET estatus = 'Disponible'
            WHERE id = %s
        """, (id_animal,))
        
        conexion.commit()
        return True
    except Exception as e:
        print(f"Error al registrar reingreso: {e}")
        return False
    finally:
        cursor.close()
        conexion.close()

def obtener_animal_reingreso(id_animal):
    """
    Obtiene información básica (ID y nombre) del animal para reingreso
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT id, nombre 
            FROM Animales
            WHERE id = %s
        """, (id_animal,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conexion.close()

def obtener_detalles_adopcion(id_animal):
    """
    Obtiene los detalles de la adopción de un animal específico
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT a.id, a.nombre, a.raza, ad.fecha_adopcion, ad.adoptante_nombre, a.estatus
            FROM Animales a
            JOIN Adopciones ad ON a.id = ad.id_animal
            WHERE a.id = %s
        """, (id_animal,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conexion.close()

def buscar_adoptados(filtro, valor):
    """
    Busca animales adoptados según un criterio
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        if filtro == "ID":
            cursor.execute("""
                SELECT a.id, a.nombre, a.raza, ad.fecha_adopcion, ad.adoptante_nombre
                FROM Animales a
                JOIN Adopciones ad ON a.id = ad.id_animal
                WHERE a.estatus = 'Adoptado' AND a.id = %s
            """, (valor,))
        elif filtro == "Nombre":
            cursor.execute("""
                SELECT a.id, a.nombre, a.raza, ad.fecha_adopcion, ad.adoptante_nombre
                FROM Animales a
                JOIN Adopciones ad ON a.id = ad.id_animal
                WHERE a.estatus = 'Adoptado' AND a.nombre LIKE %s
            """, (f"%{valor}%",))
        elif filtro == "Raza":
            cursor.execute("""
                SELECT a.id, a.nombre, a.raza, ad.fecha_adopcion, ad.adoptante_nombre
                FROM Animales a
                JOIN Adopciones ad ON a.id = ad.id_animal
                WHERE a.estatus = 'Adoptado' AND a.raza LIKE %s
            """, (f"%{valor}%",))
        else:
            # Si no hay filtro, obtener todos
            return listar_animales_adoptados()
            
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()