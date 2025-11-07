#!/usr/bin/env python3
"""
Script para configurar la base de datos
"""

import mysql.connector
from mysql.connector import Error
import config

def create_database():
    """Crear la base de datos si no existe"""
    try:
        # Conectar sin especificar base de datos
        conn = mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            port=config.DB_PORT
        )
        
        cursor = conn.cursor()
        
        # Crear la base de datos
        cursor.execute("CREATE DATABASE IF NOT EXISTS colegio_db")
        print("✅ Base de datos 'colegio_db' creada o ya existe")
        
        # Usar la base de datos
        cursor.execute("USE colegio_db")
        
        # Leer y ejecutar el script SQL
        with open('bd.sql', 'r', encoding='utf-8') as file:
            sql_script = file.read()
        
        # Dividir el script en comandos individuales
        commands = sql_script.split(';')
        
        for command in commands:
            command = command.strip()
            if command and not command.startswith('--') and not command.startswith('/*'):
                try:
                    cursor.execute(command)
                    print(f"✅ Ejecutado: {command[:50]}...")
                except Error as e:
                    if "already exists" not in str(e).lower():
                        print(f"⚠️  Advertencia: {e}")
        
        conn.commit()
        print("✅ Script SQL ejecutado correctamente")
        
        cursor.close()
        conn.close()
        return True
        
    except Error as e:
        print(f"❌ Error al configurar la base de datos: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Configurando base de datos...")
    if create_database():
        print("🎉 Base de datos configurada correctamente!")
    else:
        print("❌ Error al configurar la base de datos")
