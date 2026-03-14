#!/usr/bin/env python3
"""
Demostracion del Sistema de Inventario y Economia RPG
Muestra las funcionalidades principales sin requerir interaccion del usuario
"""

import os
import sys
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

load_dotenv()

def getDbConnection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'wackxion'),
            password=os.getenv('DB_PASSWORD', 'braian2672'),
            port=int(os.getenv('DB_PORT', 3306)),
            database=os.getenv('DB_NAME', 'inventario_rpg')
        )
        return connection
    except Error as e:
        print("Error al conectar a MariaDB: {}".format(e))
        return None

def demoJugadores():
    print("\n=== DEMOSTRACION: Jugadores ===")
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM jugadores")
        jugadores = cursor.fetchall()
        print("Jugadores existentes:")
        for jugador in jugadores:
            print("  ID: {} | Nombre: {} | Oro: {} | Nivel: {} | XP: {}".format(
                jugador['id'], jugador['nombre'], jugador['oro'], 
                jugador['nivel'], jugador['experiencia']))
        
        if jugadores:
            jugadorId = jugadores[0]['id']
            cursor.execute("UPDATE jugadores SET oro = oro + 50 WHERE id = %s", (jugadorId,))
            connection.commit()
            print("\nSe dio 50 oro al jugador {} (ID: {})".format(
                jugadores[0]['nombre'], jugadorId))
            
            cursor.execute("SELECT * FROM jugadores WHERE id = %s", (jugadorId,))
            jugadorActualizado = cursor.fetchone()
            print("Nuevo estado: Oro: {}".format(jugadorActualizado['oro']))
        
    except Error as e:
        print("Error en demostracion de jugadores: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def demoItems():
    print("\n=== DEMOSTRACION: Items ===")
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM items")
        items = cursor.fetchall()
        print("Items disponibles:")
        for item in items:
            print("  ID: {} | Nombre: {} | Tipo: {} | Rareza: {} | Valor: {} | Ataque: {} | Defensa: {} | Cura: {}".format(
                item['id'], item['nombre'], item['tipo'], item['rareza'], 
                item['valor_base'], item['ataque_mod'], item['defensa_mod'], item['cura_mod']))
        
        cursor.execute("SELECT * FROM items WHERE tipo = %s", ('arma',))
        armas = cursor.fetchall()
        print("\nArmas disponibles:")
        for arma in armas:
            print("  {} (Ataque: {})".format(arma['nombre'], arma['ataque_mod']))
            
    except Error as e:
        print("Error en demostracion de items: {}".format(e))
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def demoInventario():
    print("\n=== DEMOSTRACION: Inventario ===")
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = """
        SELECT j.nombre as jugador, i.nombre as item, inv.cantidad, 
               i.tipo, i.rareza
        FROM inventario inv
        JOIN jugadores j ON inv.jugador_id = j.id
        JOIN items i ON inv.item_id = i.id
        ORDER BY j.nombre, i.nombre
        """
        cursor.execute(query)
        inventario = cursor.fetchall()
        
        print("Inventario actual:")
        if inventario:
            for item in inventario:
                print("  {} | {} | Cantidad: {} | Tipo: {} | Rareza: {}".format(
                    item['jugador'], item['item'], item['cantidad'], 
                    item['tipo'], item['rareza']))
        else:
            print("  (Inventario vacio)")
        
        cursor.execute("SELECT id FROM jugadores LIMIT 1")
        jugadorResult = cursor.fetchone()
        cursor.execute("SELECT id FROM items LIMIT 1")
        itemResult = cursor.fetchone()
        
        if jugadorResult and itemResult:
            jugadorId = jugadorResult['id']
            itemId = itemResult['id']
            
            cursor.execute("SELECT cantidad FROM inventario WHERE jugador_id = %s AND item_id = %s", 
                          (jugadorId, itemId))
            result = cursor.fetchone()
            
            if result:
                nuevaCantidad = result['cantidad'] + 2
                cursor.execute("UPDATE inventario SET cantidad = %s WHERE jugador_id = %s AND item_id = %s",
                              (nuevaCantidad, jugadorId, itemId))
                print("\nSe agregaron 2 unidades adicionales del item al inventario del jugador. Nueva cantidad: {}".format(nuevaCantidad))
            else:
                cursor.execute("INSERT INTO inventario (jugador_id, item_id, cantidad) VALUES (%s, %s, %s)",
                              (jugadorId, itemId, 3))
                print("\nSe agregaron 3 unidades del item al inventario del jugador.")
            
            connection.commit()
            
            cursor.execute(query)
            inventarioActualizado = cursor.fetchall()
            print("\nInventario actualizado:")
            for item in inventarioActualizado:
                print("  {} | {} | Cantidad: {} | Tipo: {} | Rareza: {}".format(
                    item['jugador'], item['item'], item['cantidad'], 
                    item['tipo'], item['rareza']))
        
    except Error as e:
        print("Error en demostracion de inventario: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def demoMejoraEquipo():
    print("\n=== DEMOSTRACION: Mejorar Equipo ===")
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT id, nombre, oro FROM jugadores LIMIT 1")
        jugador = cursor.fetchone()
        
        if not jugador:
            print("No hay jugadores para mejorar equipo.")
            return
        
        jugadorId = jugador['id']
        jugadorNombre = jugador['nombre']
        oroActual = jugador['oro']
        
        print("Jugador: {} | Oro actual: {}".format(jugadorNombre, oroActual))
        
        cursor.execute("""
            SELECT i.id as inventarioId, it.id as itemId, it.nombre as item, 
                   it.tipo, it.ataque_mod, it.defensa_mod, it.cura_mod, it.valor_base
            FROM inventario i
            JOIN items it ON i.item_id = it.id
            WHERE i.jugador_id = %s
            LIMIT 1
        """, (jugadorId,))
        itemInventario = cursor.fetchone()
        
        if not itemInventario:
            print("El jugador no tiene items para mejorar.")
            return
        
        print("\nItem a mejorar: {}".format(itemInventario['item']))
        print("Estadisticas actuales: Ataque: {} | Defensa: {} | Cura: {}".format(
            itemInventario['ataque_mod'], itemInventario['defensa_mod'], itemInventario['cura_mod']))
        
        costoMejora = itemInventario['valor_base'] * 2
        
        print("Costo de mejora: {} oro".format(costoMejora))
        
        if oroActual < costoMejora:
            print("No tiene suficiente oro. Dando oro para demo...")
            cursor.execute("UPDATE jugadores SET oro = oro + {} WHERE id = %s".format(costoMejora + 100), (jugadorId,))
            connection.commit()
            cursor.execute("SELECT oro FROM jugadores WHERE id = %s", (jugadorId,))
            oroActual = cursor.fetchone()['oro']
            print("Nuevo oro: {}".format(oroActual))
        
        cursor.execute("""
            UPDATE items 
            SET ataque_mod = ataque_mod + 2
            WHERE id = %s
        """, (itemInventario['itemId'],))
        
        cursor.execute("UPDATE jugadores SET oro = oro - %s WHERE id = %s", (costoMejora, jugadorId))
        
        connection.commit()
        
        cursor.execute("SELECT ataque_mod FROM items WHERE id = %s", (itemInventario['itemId'],))
        nuevoAtaque = cursor.fetchone()['ataque_mod']
        
        cursor.execute("SELECT oro FROM jugadores WHERE id = %s", (jugadorId,))
        nuevoOro = cursor.fetchone()['oro']
        
        print("\n*** MEJORA EXITOSA ***")
        print("Item: {} | Ataque anterior: {} -> Ataque nuevo: {}".format(
            itemInventario['item'], itemInventario['ataque_mod'], nuevoAtaque))
        print("Oro gastado: {} | Oro restante: {}".format(costoMejora, nuevoOro))
        
    except Error as e:
        print("Error en demostracion de mejora de equipo: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def demoVenta():
    print("\n=== DEMOSTRACION: Venta de Items ===")
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT i.id as inventarioId, j.id as jugadorId, j.nombre as jugador,
                   it.id as itemId, it.nombre as item, it.valor_base, i.cantidad
            FROM inventario i
            JOIN jugadores j ON i.jugador_id = j.id
            JOIN items it ON i.item_id = it.id
            LIMIT 1
        """)
        item = cursor.fetchone()
        
        if not item:
            print("No hay items en inventario para vender.")
            return
        
        print("Item encontrado: {} (x{}) | Valor: {} oro".format(
            item['item'], item['cantidad'], item['valor_base']))
        
        valorVenta = item['valor_base'] * item['cantidad']
        jugadorId = item['jugadorId']
        
        cursor.execute("DELETE FROM inventario WHERE id = %s", (item['inventarioId'],))
        
        cursor.execute("UPDATE jugadores SET oro = oro + %s WHERE id = %s", (valorVenta, jugadorId))
        
        connection.commit()
        
        cursor.execute("SELECT oro FROM jugadores WHERE id = %s", (jugadorId,))
        nuevoOro = cursor.fetchone()['oro']
        
        print("\n*** VENTA EXITOSA ***")
        print("Se vendio {} unidades de {} por {} oro".format(
            item['cantidad'], item['item'], valorVenta))
        print("Oro del jugador: {}".format(nuevoOro))
        
    except Error as e:
        print("Error en demostracion de venta: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def demoConsultasAvanzadas():
    print("\n=== DEMOSTRACION: Consultas Avanzadas ===")
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        query = """
        SELECT j.nombre as jugador, 
               SUM(i.valor_base * inv.cantidad) as valorTotalInventario,
               COUNT(DISTINCT i.id) as tiposDeItemsDiferentes,
               SUM(inv.cantidad) as totalItems
        FROM inventario inv
        JOIN jugadores j ON inv.jugador_id = j.id
        JOIN items i ON inv.item_id = i.id
        GROUP BY j.id, j.nombre
        ORDER BY valorTotalInventario DESC
        """
        cursor.execute(query)
        resultados = cursor.fetchall()
        
        print("Valor del inventario por jugador:")
        for resultado in resultados:
            print("  {}: Valor total = {} oro | {} tipos de items | {} items totales".format(
                resultado['jugador'], resultado['valorTotalInventario'], 
                resultado['tiposDeItemsDiferentes'], resultado['totalItems']))
        
        query = """
        SELECT j.nombre as jugador, i.nombre as item, i.rareza,
               (i.valor_base * inv.cantidad) as valorTotal,
               inv.cantidad as cantidad
        FROM inventario inv
        JOIN jugadores j ON inv.jugador_id = j.id
        JOIN items i ON inv.item_id = i.id
        ORDER BY valorTotal DESC
        LIMIT 5
        """
        cursor.execute(query)
        resultados = cursor.fetchall()
        
        print("\nTop 5 items mas valiosos en inventario:")
        for resultado in resultados:
            print("  {} posee {} x {} (valor total: {} oro)".format(
                resultado['jugador'], resultado['cantidad'], resultado['item'], 
                resultado['valorTotal']))
        
    except Error as e:
        print("Error en demostracion de consultas avanzadas: {}".format(e))
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def main():
    print("Sistema de Inventario y Economia RPG - DEMOSTRACION")
    print("=" * 60)
    
    connection = getDbConnection()
    if not connection:
        print("No se pudo establecer conexion con la base de datos.")
        print("Por favor, verifique que:")
        print("   1. MariaDB este ejecutandose")
        print("   2. Las credenciales en .env sean correctas")
        print("   3. El servidor este accesible en el host y puerto especificados")
        return
    
    print("Conexion a base de datos establecida correctamente")
    connection.close()
    
    demoJugadores()
    demoItems()
    demoInventario()
    demoMejoraEquipo()
    demoVenta()
    demoConsultasAvanzadas()
    
    print("\n" + "=" * 60)
    print("Demostracion completada exitosamente!")
    print("El sistema muestra las funcionalidades CRUD completas:")
    print("- CREATE: Agregar items al inventario")
    print("- READ: Consultar jugadores, items e inventario")
    print("- UPDATE: Mejorar equipo (aumentar stats)")
    print("- DELETE: Vender items")

if __name__ == "__main__":
    main()
