# 006_inventario-y-econom-a-RPG

# 🎒 Proyecto 006: Sistema de Inventario y Economía (RPG)

¡Bienvenido al Proyecto 006! Este desarrollo forma parte de mi **Reto de 100 Programas en Python** y está enfocado en la gestión avanzada de persistencia de datos mediante **MariaDB**. En este script, simulo el corazón de un videojuego RPG: el inventario y la economía del jugador.

---

### 🚀 Objetivo del Proyecto
Desarrollar un sistema CRUD completo que permita a un jugador interactuar con una base de datos real para gestionar sus pertenencias y recursos, aplicando patrones de arquitectura profesional y seguridad asistida por mi agente **Kiara**.

### 🛠️ Tecnologías y Metodología
* **Lenguaje:** Python 3.x
* **Base de Datos:** MariaDB (SQL)
* **Arquitectura:** Spec Driven Development (SDD) [2, 4]
* **Seguridad:** Manejo de credenciales mediante variables de entorno (`.env`) [5].
* **Asistencia:** Orquestación técnica por **Kiara** (Agente especializado).

---

### 📂 Estructura del Repositorio
Siguiendo los estándares de la industria [6]:

- `📁 context/`: Contiene el archivo `schema.sql` con la definición de las tablas (`jugadores`, `items`, `inventario`).
- `📁 docs/`: Documentación de requerimientos y especificaciones del sistema.
- `📁 src/`: Código fuente en Python (Lógica de conexión y ejecución CRUD).
- `📄 .env.example`: Plantilla para configurar las credenciales de base de datos de forma segura.

---

### 📋 Funcionalidades (CRUD)
1. **CREATE:** Registro de nuevos ítems obtenidos o comprados.
2. **READ:** Consulta en tiempo real de la mochila del jugador y su oro disponible.
3. **UPDATE:** Sistema de "Mejora de Equipo" que actualiza las estadísticas de un ítem en la base de datos.
4. **DELETE:** Lógica para vender o descartar objetos.

---

### 🤖 Nota sobre el Desarrollo
Este proyecto ha sido orquestado bajo el rol de **Human-in-the-loop** [7]. He definido las especificaciones técnicas y supervisado la generación de código realizada por **Kiara**, asegurando que las queries SQL sean eficientes y resistentes a inyecciones.

**Desarrollado por [wackxion](https://github.com/wackxion) - Estudiante de Videojuegos en UNAHUR.**
