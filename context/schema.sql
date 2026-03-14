-- Esquema de base de datos para Sistema de Inventario y Economía RPG
-- Tablas: jugadores, items, inventario

CREATE TABLE IF NOT EXISTS jugadores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    oro INT DEFAULT 0,
    nivel INT DEFAULT 1,
    experiencia INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    descripcion TEXT,
    tipo VARCHAR(20), -- arma, armadura, pocion, material, etc.
    rareza VARCHAR(10), -- comun, poco comun, raro, epico, legendario
    valor_base INT DEFAULT 0,
    ataque_mod INT DEFAULT 0,
    defensa_mod INT DEFAULT 0,
    cura_mod INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS inventario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    jugador_id INT,
    item_id INT,
    cantidad INT DEFAULT 1,
    fecha_adquisicion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (jugador_id) REFERENCES jugadores(id),
    FOREIGN KEY (item_id) REFERENCES items(id),
    UNIQUE KEY unique_jugador_item (jugador_id, item_id)
);

-- Índices para mejorar rendimiento
CREATE INDEX idx_inventario_jugador ON inventario(jugador_id);
CREATE INDEX idx_inventario_item ON inventario(item_id);
CREATE INDEX idx_items_tipo ON items(tipo);
CREATE INDEX idx_items_rareza ON items(rareza);

-- Datos de ejemplo para iniciar
INSERT IGNORE INTO jugadores (nombre, oro, nivel, experiencia) VALUES 
('Heroe1', 100, 1, 0),
('Heroe2', 50, 1, 0);

INSERT IGNORE INTO items (nombre, descripcion, tipo, rareza, valor_base, ataque_mod, defensa_mod, cura_mod) VALUES 
('Espada de Hierro', 'Una espada básica de hierro', 'arma', 'comun', 10, 5, 0, 0),
('Escudo de Madera', 'Un escudo simple de madera', 'armadura', 'comun', 5, 0, 3, 0),
('Poción de Curación', 'Restaura 25 puntos de vida', 'pocion', 'comun', 15, 0, 0, 25),
('Hierba Mágica', 'Ingrediente para pociones', 'material', 'comun', 2, 0, 0, 0);