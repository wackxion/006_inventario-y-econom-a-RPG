# Documentación del Sistema de Inventario y Economía RPG

## Requerimientos Funcionales

1. **Gestión de Jugadores**
   - Crear, leer, actualizar y eliminar jugadores
   - Cada jugador tiene: nombre, oro, nivel y experiencia

2. **Gestión de Ítems**
   - Ítems con propiedades: nombre, descripción, tipo, rareza, valor base
   - Modificadores de estadísticas: ataque, defensa, cura

3. **Sistema de Inventario**
   - Relaciona jugadores con ítems mediante cantidad
   - Evita duplicados mediante constraint único (jugador_id, item_id)
   - Registra fecha de adquisición

4. **Operaciones CRUD**
   - CREATE: Añadir nuevos ítems al inventario
   - READ: Consultar inventario y estadísticas del jugador
   - UPDATE: Mejorar equipo (actualizar modificadores)
   - DELETE: Vender o descartar objetos

## Requerimientos No Funcionales

- **Seguridad**: Uso de variables de entorno para credenciales
- **Rendimiento**: Índices en columnas frecuentemente consultadas
- **Integridad**: Claves foráneas y constraints únicos
- **Mantenibilidad**: Código separado por capas (conexión, lógica, presentación)

## Tecnologías

- Python 3.x
- MariaDB/MySQL
- Arquitectura Spec Driven Development (SDD)