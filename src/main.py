#!/usr/bin/env python3
"""
Sistema de Inventario y Economia RPG
Punto de entrada principal del programa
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

def showMenu():
    print("\nSistema de Inventario y Economia RPG")
    print("=" * 45)
    print("1. Ver jugadores")
    print("2. Ver items")
    print("3. Ver inventario")
    print("4. Anadir item al inventario")
    print("5. Mejorar equipo")
    print("6. Vender item")
    print("7. Salir")
    print("=" * 45)

def listJugadores():
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM jugadores")
        jugadores = cursor.fetchall()
        
        if jugadores:
            print("\nJugadores:")
            print("-" * 50)
            for jugador in jugadores:
                print("ID: {} | Nombre: {} | Oro: {} | Nivel: {} | XP: {}".format(
                    jugador['id'], jugador['nombre'], jugador['oro'], 
                    jugador['nivel'], jugador['experiencia']))
        else:
            print("\nNo hay jugadores registrados")
            
    except Error as e:
        print("Error al obtener jugadores: {}".format(e))
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def listItems():
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM items")
        items = cursor.fetchall()
        
        if items:
            print("\nItems disponibles:")
            print("-" * 80)
            for item in items:
                print("ID: {} | Nombre: {} | Tipo: {} | Rareza: {} | Valor: {} | Ataque: {} | Defensa: {} | Cura: {}".format(
                    item['id'], item['nombre'], item['tipo'], item['rareza'], 
                    item['valor_base'], item['ataque_mod'], item['defensa_mod'], item['cura_mod']))
        else:
            print("\nNo hay items registrados")
            
    except Error as e:
        print("Error al obtener items: {}".format(e))
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def listInventario():
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        query = """
        SELECT i.id as inventarioId, j.nombre as jugador, it.nombre as item, 
               i.cantidad, it.tipo, it.rareza, it.ataque_mod, it.defensa_mod, it.cura_mod,
               it.valor_base, i.fecha_adquisicion
        FROM inventario i
        JOIN jugadores j ON i.jugador_id = j.id
        JOIN items it ON i.item_id = it.id
        ORDER BY j.nombre, it.nombre
        """
        cursor.execute(query)
        inventario = cursor.fetchall()
        
        if inventario:
            print("\nInventario de jugadores:")
            print("-" * 110)
            for item in inventario:
                print("Jugador: {} | Item: {} | Cant: {} | Tipo: {} | Rareza: {} | Atq: {} | Def: {} | Cura: {} | Valor: {}".format(
                    item['jugador'], item['item'], item['cantidad'], 
                    item['tipo'], item['rareza'], item['ataque_mod'], 
                    item['defensa_mod'], item['cura_mod'], item['valor_base']))
        else:
            print("\nNo hay items en el inventario")
            
    except Error as e:
        print("Error al obtener inventario: {}".format(e))
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def addItemToInventory():
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor()
        
        cursor.execute("SELECT id, nombre FROM jugadores")
        jugadores = cursor.fetchall()
        if not jugadores:
            print("\nNo hay jugadores registrados. Primero cree un jugador.")
            return
            
        print("\nJugadores disponibles:")
        for j in jugadores:
            print("ID: {} | Nombre: {} | Oro: {}".format(j[0], j[1], "-"))
        
        cursor.execute("SELECT id, nombre, valor_base FROM items")
        items = cursor.fetchall()
        if not items:
            print("\nNo hay items disponibles.")
            return
            
        print("\nItems disponibles:")
        for i in items:
            print("ID: {} | Nombre: {} | Valor: {} oro".format(i[0], i[1], i[2]))
        
        try:
            jugadorId = int(input("\nSeleccione el ID del jugador: "))
            itemId = int(input("Seleccione el ID del item: "))
            cantidad = int(input("Cantidad a anadir: "))
            
            if cantidad <= 0:
                print("La cantidad debe ser mayor que cero.")
                return
                
        except ValueError:
            print("Por favor ingrese numeros validos.")
            return
        
        cursor.execute("SELECT COUNT(*) FROM jugadores WHERE id = %s", (jugadorId,))
        if cursor.fetchone()[0] == 0:
            print("No existe jugador con ID {}".format(jugadorId))
            return
            
        cursor.execute("SELECT COUNT(*) FROM items WHERE id = %s", (itemId,))
        if cursor.fetchone()[0] == 0:
            print("No existe item con ID {}".format(itemId))
            return
        
        cursor.execute("SELECT cantidad FROM inventario WHERE jugador_id = %s AND item_id = %s", 
                      (jugadorId, itemId))
        result = cursor.fetchone()
        
        if result:
            nuevaCantidad = result[0] + cantidad
            cursor.execute("UPDATE inventario SET cantidad = %s WHERE jugador_id = %s AND item_id = %s",
                          (nuevaCantidad, jugadorId, itemId))
            print("Se actualizo el inventario. Nueva cantidad: {}".format(nuevaCantidad))
        else:
            cursor.execute("INSERT INTO inventario (jugador_id, item_id, cantidad) VALUES (%s, %s, %s)",
                          (jugadorId, itemId, cantidad))
            print("Se anadio {} unidad(es) del item al inventario del jugador.".format(cantidad))
        
        connection.commit()
        
    except Error as e:
        print("Error al anadir item al inventario: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def mejorarEquipo():
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT id, nombre, oro FROM jugadores")
        jugadores = cursor.fetchall()
        if not jugadores:
            print("\nNo hay jugadores registrados.")
            return
        
        print("\nJugadores disponibles:")
        for j in jugadores:
            print("ID: {} | Nombre: {} | Oro: {}".format(j['id'], j['nombre'], j['oro']))
        
        try:
            jugadorId = int(input("\nSeleccione el ID del jugador: "))
        except ValueError:
            print("Por favor ingrese un numero valido.")
            return
        
        cursor.execute("SELECT oro FROM jugadores WHERE id = %s", (jugadorId,))
        result = cursor.fetchone()
        if not result:
            print("No existe jugador con ID {}".format(jugadorId))
            return
        
        oroActual = result['oro']
        print("Oro actual: {}".format(oroActual))
        
        query = """
        SELECT i.id as inventarioId, j.nombre as jugador, it.id as itemId, it.nombre as item, 
               it.tipo, it.rareza, it.ataque_mod, it.defensa_mod, it.cura_mod, it.valor_base,
               i.cantidad
        FROM inventario i
        JOIN jugadores j ON i.jugador_id = j.id
        JOIN items it ON i.item_id = it.id
        WHERE j.id = %s
        ORDER BY it.nombre
        """
        cursor.execute(query, (jugadorId,))
        inventario = cursor.fetchall()
        
        if not inventario:
            print("El jugador no tiene items en su inventario.")
            return
        
        print("\nInventario del jugador:")
        print("-" * 90)
        for idx, item in enumerate(inventario, 1):
            print("{}. {} | Tipo: {} | Atq: {} | Def: {} | Cura: {} | Valor: {}".format(
                idx, item['item'], item['tipo'], item['ataque_mod'], 
                item['defensa_mod'], item['cura_mod'], item['valor_base']))
        
        try:
            seleccion = int(input("\nSeleccione el numero del item a mejorar (0 para cancelar): "))
            if seleccion == 0:
                print("Operacion cancelada.")
                return
            if seleccion < 1 or seleccion > len(inventario):
                print("Seleccion invalida.")
                return
        except ValueError:
            print("Por favor ingrese un numero valido.")
            return
        
        itemSeleccionado = inventario[seleccion - 1]
        itemId = itemSeleccionado['itemId']
        itemNombre = itemSeleccionado['item']
        tipoItem = itemSeleccionado['tipo']
        
        print("\nItem seleccionado: {}".format(itemNombre))
        print("Estadisticas actuales: Ataque: {} | Defensa: {} | Cura: {}".format(
            itemSeleccionado['ataque_mod'], itemSeleccionado['defensa_mod'], itemSeleccionado['cura_mod']))
        
        print("\nTipos de mejora disponibles:")
        print("1. Mejorar ATAQUE (+2)")
        print("2. Mejorar DEFENSA (+2)")
        print("3. Mejorar CURACION (+5)")
        print("4. Mejorar TODAS (+1 a cada una)")
        
        tipoMejora = input("Seleccione tipo de mejora (1-4): ")
        
        costoBase = itemSeleccionado['valor_base'] * 2
        costoMejora = costoBase
        
        print("\nCosto de mejora: {} oro".format(costoMejora))
        
        if oroActual < costoMejora:
            print("No tienes suficiente oro. Oro actual: {} | Oro requerido: {}".format(oroActual, costoMejora))
            return
        
        confirmar = input("Confirmar mejora? (s/n): ").lower()
        if confirmar != 's':
            print("Operacion cancelada.")
            return
        
        aumentoAtaque = 0
        aumentoDefensa = 0
        aumentoCura = 0
        
        if tipoMejora == '1':
            aumentoAtaque = 2
        elif tipoMejora == '2':
            aumentoDefensa = 2
        elif tipoMejora == '3':
            aumentoCura = 5
        elif tipoMejora == '4':
            aumentoAtaque = 1
            aumentoDefensa = 1
            aumentoCura = 1
        else:
            print("Tipo de mejora invalido.")
            return
        
        nuevoAtaque = itemSeleccionado['ataque_mod'] + aumentoAtaque
        nuevaDefensa = itemSeleccionado['defensa_mod'] + aumentoDefensa
        nuevaCura = itemSeleccionado['cura_mod'] + aumentoCura
        
        cursor.execute("""
            UPDATE items 
            SET ataque_mod = %s, defensa_mod = %s, cura_mod = %s 
            WHERE id = %s
        """, (nuevoAtaque, nuevaDefensa, nuevaCura, itemId))
        
        cursor.execute("UPDATE jugadores SET oro = oro - %s WHERE id = %s", (costoMejora, jugadorId))
        
        connection.commit()
        
        print("\n*** MEJORA EXITOSA ***")
        print("Item: {}".format(itemNombre))
        print("Estadisticas anteriores: Ataque: {} | Defensa: {} | Cura: {}".format(
            itemSeleccionado['ataque_mod'], itemSeleccionado['defensa_mod'], itemSeleccionado['cura_mod']))
        print("Estadisticas nuevas:     Ataque: {} | Defensa: {} | Cura: {}".format(
            nuevoAtaque, nuevaDefensa, nuevaCura))
        print("Oro gastado: {}".format(costoMejora))
        
    except Error as e:
        print("Error al mejorar equipo: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def venderItem():
    connection = getDbConnection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT id, nombre, oro FROM jugadores")
        jugadores = cursor.fetchall()
        if not jugadores:
            print("\nNo hay jugadores registrados.")
            return
        
        print("\nJugadores disponibles:")
        for j in jugadores:
            print("ID: {} | Nombre: {} | Oro: {}".format(j['id'], j['nombre'], j['oro']))
        
        try:
            jugadorId = int(input("\nSeleccione el ID del jugador: "))
        except ValueError:
            print("Por favor ingrese un numero valido.")
            return
        
        cursor.execute("SELECT oro FROM jugadores WHERE id = %s", (jugadorId,))
        result = cursor.fetchone()
        if not result:
            print("No existe jugador con ID {}".format(jugadorId))
            return
        
        query = """
        SELECT i.id as inventarioId, it.id as itemId, it.nombre as item, 
               it.tipo, it.rareza, it.valor_base, i.cantidad
        FROM inventario i
        JOIN items it ON i.item_id = it.id
        WHERE i.jugador_id = %s
        ORDER BY it.nombre
        """
        cursor.execute(query, (jugadorId,))
        inventario = cursor.fetchall()
        
        if not inventario:
            print("El jugador no tiene items en su inventario.")
            return
        
        print("\nInventario del jugador:")
        print("-" * 70)
        for idx, item in enumerate(inventario, 1):
            valorTotal = item['valor_base'] * item['cantidad']
            print("{}. {} (x{}) | Tipo: {} | Valor unitario: {} | Valor total: {}".format(
                idx, item['item'], item['cantidad'], item['tipo'], 
                item['valor_base'], valorTotal))
        
        try:
            seleccion = int(input("\nSeleccione el numero del item a vender (0 para cancelar): "))
            if seleccion == 0:
                print("Operacion cancelada.")
                return
            if seleccion < 1 or seleccion > len(inventario):
                print("Seleccion invalida.")
                return
        except ValueError:
            print("Por favor ingrese un numero valido.")
            return
        
        itemSeleccionado = inventario[seleccion - 1]
        itemId = itemSeleccionado['itemId']
        itemNombre = itemSeleccionado['item']
        cantidad = itemSeleccionado['cantidad']
        valorUnitario = itemSeleccionado['valor_base']
        
        print("\nItem seleccionado: {} (x{})".format(itemNombre, cantidad))
        print("Valor por unidad: {} oro".format(valorUnitario))
        
        cantidadVender = cantidad
        if cantidad > 1:
            try:
                cantidadVender = int(input("Cuantas unidades desea vender? ({} disponibles): ".format(cantidad)))
                if cantidadVender < 1 or cantidadVender > cantidad:
                    print("Cantidad invalida.")
                    return
            except ValueError:
                print("Por favor ingrese un numero valido.")
                return
        
        valorVenta = valorUnitario * cantidadVender
        
        print("\nTotal a recibir: {} oro".format(valorVenta))
        
        confirmar = input("Confirmar venta? (s/n): ").lower()
        if confirmar != 's':
            print("Operacion cancelada.")
            return
        
        if cantidadVender == cantidad:
            cursor.execute("DELETE FROM inventario WHERE id = %s", (itemSeleccionado['inventarioId'],))
            print("Item eliminado del inventario.")
        else:
            nuevaCantidad = cantidad - cantidadVender
            cursor.execute("UPDATE inventario SET cantidad = %s WHERE id = %s", 
                          (nuevaCantidad, itemSeleccionado['inventarioId']))
            print("Quedan {} unidades del item.".format(nuevaCantidad))
        
        cursor.execute("UPDATE jugadores SET oro = oro + %s WHERE id = %s", (valorVenta, jugadorId))
        
        connection.commit()
        
        print("\n*** VENTA EXITOSA ***")
        print("Has vendido {} unidad(es) de {} por {} oro".format(cantidadVender, itemNombre, valorVenta))
        
    except Error as e:
        print("Error al vender item: {}".format(e))
        connection.rollback()
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def main():
    print("Sistema de Inventario y Economia RPG")
    print("=" * 45)
    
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
    
    while True:
        showMenu()
        try:
            opcion = input("\nSeleccione una opcion (1-7): ").strip()
            
            if opcion == '1':
                listJugadores()
            elif opcion == '2':
                listItems()
            elif opcion == '3':
                listInventario()
            elif opcion == '4':
                addItemToInventory()
            elif opcion == '5':
                mejorarEquipo()
            elif opcion == '6':
                venderItem()
            elif opcion == '7':
                print("\nGracias por usar el Sistema de Inventario y Economia RPG!")
                break
            else:
                print("Opcion no valida. Por favor seleccione un numero del 1 al 7.")
                
        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario. Hasta luego!")
            break
        except Exception as e:
            print("Error inesperado: {}".format(e))

if __name__ == "__main__":
    main()
