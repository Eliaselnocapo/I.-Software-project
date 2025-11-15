import mysql.connector

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        port=33067,                 # El puerto que configuraste en MySQL
        user="root",
        password="1234p",   # La contraseña que usaste en instalación
        database="AlbergueChihii"
    )

if __name__ == "__main__":
    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES;")
        tablas = cursor.fetchall()
        print("Tablas en la base de datos:")
        for tabla in tablas:
            print(tabla)
        conn.close()
    except mysql.connector.Error as err:
        print(f"Error al conectar: {err}")
