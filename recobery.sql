-- =========================================================
-- Script SQL — Sistema de Gestión de Ventas
-- =========================================================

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
CREATE TABLE productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sku VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    precio DECIMAL(12,2) NOT NULL,
    stock INT NOT NULL DEFAULT 0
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


USE gestion_ventas;

-- ===== Proveedores =====
INSERT INTO proveedores (nombre, calle, numero, comunidad, ciudad, telefono, pagina_web) VALUES
('Distribuidora Norte', 'Av. Principal', '101', 'Centro', 'Madrid', '911111111', 'http://distribuidor-norte.com'),
('Importadora Sur', 'Calle Falsa', '202', 'Sur', 'Sevilla', '955222222', 'http://importadora-sur.com'),
('Mayorista Este', 'Calle Mayor', '33', 'Este', 'Valencia', '963333333', 'http://mayorista-este.com'),
('Proveedora Oeste', 'Gran Vía', '44', 'Oeste', 'Barcelona', '934444444', 'http://proveedora-oeste.com'),
('Global Supplies', 'Calle Comercio', '55', 'Norte', 'Bilbao', '944555555', 'http://globalsupplies.com');

-- ===== Clientes =====
INSERT INTO clientes (nombre, calle, numero, comunidad, ciudad) VALUES
('Juan Pérez', 'Calle Luna', '10', 'Centro', 'Madrid'),
('María García', 'Av. Sol', '20', 'Sur', 'Sevilla'),
('Carlos Ruiz', 'Calle Estrella', '30', 'Este', 'Valencia'),
('Ana López', 'Calle Mar', '40', 'Oeste', 'Barcelona'),
('Pedro Torres', 'Av. Río', '50', 'Norte', 'Bilbao');

-- Teléfonos de clientes
INSERT INTO clientes_telefonos (cliente_id, telefono) VALUES
(1, '600111111'), (1, '600222222'),
(2, '600333333'),
(3, '600444444'), (3, '600555555'),
(4, '600666666'),
(5, '600777777');

-- ===== Productos =====
INSERT INTO productos (sku, nombre, precio, stock) VALUES
('P001', 'Laptop HP', 750.00, 10),
('P002', 'Mouse Logitech', 25.00, 50),
('P003', 'Teclado Mecánico', 60.00, 30),
('P004', 'Monitor Samsung 24"', 180.00, 15),
('P005', 'Impresora Epson', 120.00, 20);

-- ===== Ventas =====
INSERT INTO ventas (cliente_id, fecha, total) VALUES
(1, NOW(), 775.00),
(2, NOW(), 245.00);

-- Partidas de ventas
INSERT INTO ventas_partidas (venta_id, producto_id, cantidad, precio_unitario, subtotal) VALUES
(1, 1, 1, 750.00, 750.00),  -- Laptop HP
(1, 2, 1, 25.00, 25.00),   -- Mouse Logitech
(2, 2, 5, 25.00, 125.00),  -- 5 Mouses
(2, 3, 2, 60.00, 120.00);  -- 2 Teclados
