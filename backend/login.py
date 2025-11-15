# backend/autenticacion.py
from backend.conexion import obtener_conexion
import hashlib

def autenticar_usuario(usuario, password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.callproc('ValidarUsuario', [usuario])
        for result in cursor.stored_results():
            row = result.fetchone()
            if row:
                db_id, db_contrasena, db_rol = row
                if password_hash == db_contrasena:
                    return {'id': db_id, 'rol': db_rol}
        return None
    except Exception as e:
        print("Error en autenticación:", e)
        return None
    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass
