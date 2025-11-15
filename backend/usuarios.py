from backend.conexion import obtener_conexion
import hashlib

def registrar_usuario(usuario, contrasena, rol='trabajador'):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        contrasena_cifrada = hashlib.sha256(contrasena.encode()).hexdigest()
        cursor.callproc('AgregarUsuario', [usuario, contrasena_cifrada, rol])
        conexion.commit()
    except Exception as e:
        print("Error al registrar usuario:", e)
        raise
    finally:
        cursor.close()
        conexion.close()

def listar_usuarios():
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT id, usuario, contrasena FROM Usuarios WHERE rol='trabajador'")        
        resultados = cursor.fetchall()
        return resultados
    except Exception as e:
        print("Error al listar usuarios:", e)
        raise
    finally:
        cursor.close()
        conexion.close()

def editar_usuario(id_usuario, usuario, contrasena=None, rol='trabajador'):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        if contrasena:
            contrasena_cifrada = hashlib.sha256(contrasena.encode()).hexdigest()
            cursor.callproc('CambiarContrasena', [id_usuario, contrasena_cifrada])
        # Para editar nombre usuario y rol, debes tener un procedimiento similar o hacer UPDATE directo
        # Aquí ejemplo UPDATE simple:
        cursor.execute("UPDATE Usuarios SET usuario=%s, rol=%s WHERE id=%s", (usuario, rol, id_usuario))
        conexion.commit()
    except Exception as e:
        print("Error al editar usuario:", e)
        raise
    finally:
        cursor.close()
        conexion.close()

def eliminar_usuario(id_usuario):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.callproc('EliminarTrabajador', [id_usuario])
        conexion.commit()
    except Exception as e:
        print("Error al eliminar usuario:", e)
        raise
    finally:
        cursor.close()
        conexion.close()
