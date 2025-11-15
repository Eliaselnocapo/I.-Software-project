import mysql.connector

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",             # Cambia esto si usas otro nombre de usuario
        password="1234", # Cambia esto por tu contraseña real
        database="AlbergueChihii",
        port=33067
    )
