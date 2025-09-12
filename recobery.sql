-- =========================================================
-- Script SQL — Sistema de Gestión de Ventas
-- =========================================================

DROP database gestion_ventas;

CREATE DATABASE IF NOT EXISTS gestion_ventas
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE gestion_ventas;

-- =======================
-- Tabla: proveedores
-- =======================
CREATE TABLE proveedores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    calle VARCHAR(120) NOT NULL,
    numero VARCHAR(20) NOT NULL,
    comunidad VARCHAR(120) NOT NULL,
    ciudad VARCHAR(120) NOT NULL,
    telefono VARCHAR(30) NOT NULL,
    pagina_web VARCHAR(255) NULL
) ENGINE=InnoDB;

-- =======================
-- Tabla: clientes
-- =======================
CREATE TABLE clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    calle VARCHAR(120) NOT NULL,
    numero VARCHAR(20) NOT NULL,
    comunidad VARCHAR(120) NOT NULL,
    ciudad VARCHAR(120) NOT NULL
) ENGINE=InnoDB;

-- =======================
-- Tabla: clientes_telefonos
-- =======================
CREATE TABLE clientes_telefonos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    telefono VARCHAR(30) NOT NULL,
    CONSTRAINT fk_clientes_telefonos_cliente
        FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

-- =======================
-- Tabla: productos
-- =======================

CREATE TABLE categorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sku VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    precio DECIMAL(12,2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    categoria_id INT,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- =======================
-- Tabla: ventas
-- =======================
CREATE TABLE ventas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(12,2) NOT NULL DEFAULT 0,
    CONSTRAINT fk_ventas_cliente
        FOREIGN KEY (cliente_id) REFERENCES clientes(id)
) ENGINE=InnoDB;

-- =======================
-- Tabla: ventas_partidas
-- =======================
CREATE TABLE ventas_partidas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    venta_id INT NOT NULL,
    producto_id INT NOT NULL,
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(12,2) NOT NULL,
    subtotal DECIMAL(12,2) NOT NULL,
    CONSTRAINT fk_ventas_partidas_venta
        FOREIGN KEY (venta_id) REFERENCES ventas(id)
        ON DELETE CASCADE,
    CONSTRAINT fk_ventas_partidas_producto
        FOREIGN KEY (producto_id) REFERENCES productos(id)
) ENGINE=InnoDB;

INSERT INTO clientes (nombre, calle, numero, comunidad, ciudad)
VALUES 
  ('Juan Pérez', 'Av. Reforma', '123', 'Centro', 'Ciudad de México'),
  ('Ana Gómez', 'Calle 5', '45B', 'Las Palmas', 'Guadalajara'),
  ('Luis Torres', 'Boulevard Norte', '88', 'Industrial', 'Monterrey');


INSERT INTO clientes_telefonos (cliente_id, telefono)
VALUES 
  (1, '555-1234'),
  (1, '555-5678'),
  (2, '333-9876'),
  (3, '818-4567');


INSERT INTO proveedores (nombre, calle, numero, comunidad, ciudad, telefono, pagina_web)
VALUES 
  ('Distribuidora Central', 'Av. Juárez', '101', 'Centro', 'Puebla', '222-3344', 'https://central.com'),
  ('Tech Supplies', 'Calle 8', '77', 'Tecnológico', 'Querétaro', '442-7788', 'https://techsupplies.mx');


INSERT INTO categorias (nombre)
VALUES 
  ('Electrónica'),
  ('Papelería'),
  ('Alimentos');


INSERT INTO productos (sku, nombre, precio, stock, categoria_id)
VALUES 
  ('ELEC-001', 'Audífonos Bluetooth', 499.99, 50, 1),
  ('ELEC-002', 'Mouse Inalámbrico', 299.00, 30, 1),
  ('PAPE-001', 'Cuaderno Profesional', 45.50, 100, 2),
  ('ALIM-001', 'Caja de Galletas', 89.90, 80, 3);
