import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="Escuela",   # Cambia si usas otro nombre
        user="postgres",      # Tu usuario
        password="12345"      # Tu contraseña
    )