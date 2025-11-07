import mysql.connector
from mysql.connector import Error
import config

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            database=config.DB_DATABASE,
            port=config.DB_PORT
        )
        return conn
    except Error as e:
        print("Error al conectar a la base de datos:", e)
        return None

def execute_query(query, params=None):
    conn = get_connection()
    if not conn:
        return None
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params or ())
        # en caso de SELECT
        if query.strip().lower().startswith("select"):
            results = cursor.fetchall()
        else:
            conn.commit()
            results = {"affected_rows": cursor.rowcount}
        cursor.close()
        conn.close()
        return results
    except Error as e:
        print("Error al ejecutar la consulta:", e)
        return None
