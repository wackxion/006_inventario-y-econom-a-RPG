#!/usr/bin/env python3
"""
Script de prueba y configuracion de conexion a MariaDB
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

def setupDatabase():
    connection = None
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'wackxion'),
            password=os.getenv('DB_PASSWORD', 'braian2672'),
            port=int(os.getenv('DB_PORT', 3306))
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            dbName = os.getenv('DB_NAME', 'inventario_rpg')
            
            cursor.execute("CREATE DATABASE IF NOT EXISTS {}".format(dbName))
            print("Base de datos '{}' creada o ya existia.".format(dbName))
            
            cursor.execute("USE {}".format(dbName))
            print("Usando base de datos: {}".format(dbName))
            
            schemaPath = os.path.join(os.path.dirname(__file__), '..', 'context', 'schema.sql')
            with open(schemaPath, 'r', encoding='utf-8') as f:
                sqlScript = f.read()
            
            statements = sqlScript.split(';')
            for statement in statements:
                statement = statement.strip()
                if statement:
                    try:
                        cursor.execute(statement)
                    except Error as e:
                        if "already exists" not in str(e) and "Duplicate entry" not in str(e):
                            print("Advertencia al ejecutar: {}... -> {}".format(statement[:50], e))
            
            connection.commit()
            print("Esquema de base de datos ejecutado correctamente.")
            
            cursor.execute("SHOW TABLES;")
            tables = cursor.fetchall()
            print("Tablas creadas: {}".format([table[0] for table in tables]))
            
            cursor.close()
            
    except Error as e:
        print("Error al configurar MariaDB: {}".format(e))
        
    finally:
        if connection and connection.is_connected():
            connection.close()
            print("Conexion al servidor cerrada")

def testConnection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'wackxion'),
            password=os.getenv('DB_PASSWORD', 'braian2672'),
            port=int(os.getenv('DB_PORT', 3306)),
            database=os.getenv('DB_NAME', 'inventario_rpg')
        )
        
        if connection.is_connected():
            dbInfo = connection.get_server_info()
            print("Conectado a MariaDB Server version {}".format(dbInfo))
            
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            print("Conectado a la base de datos: {}".format(record[0]))
            
            cursor.execute("SELECT COUNT(*) FROM jugadores;")
            jugadorCount = cursor.fetchone()[0]
            print("Numero de jugadores en la base de datos: {}".format(jugadorCount))
            
            cursor.close()
            
    except Error as e:
        print("Error al conectar a MariaDB: {}".format(e))
        
    finally:
        if 'connection' in locals() and connection.is_connected():
            connection.close()
            print("Conexion cerrada")

if __name__ == "__main__":
    print("Sistema de Inventario y Economia RPG - Configuracion de Base de Datos")
    print("=" * 70)
    
    setupDatabase()
    print()
    testConnection()
