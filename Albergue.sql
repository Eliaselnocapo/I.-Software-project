CREATE DATABASE AlbergueChihii;
USE AlbergueChihii;

-- ========================================
-- Tabla principal: Animales
-- ========================================
CREATE TABLE Animales (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(50),
    edad INT,
    raza VARCHAR(50),
    tamano VARCHAR(20),
    peso DECIMAL(5,2),
    vacunado BOOLEAN,
    castrado BOOLEAN,
    enfermo BOOLEAN,
    sexo ENUM('M', 'H'),  -- M = Macho, H = Hembra
    peligrosidad TINYINT, -- Nivel de peligrosidad del 1 al 5
    anotaciones TEXT,
    estatus ENUM('Disponible', 'Adoptado', 'Eutanasia', 'Reingresado', 'Sin estatus') DEFAULT 'Sin estatus'
);

-- puede guardar, por ejemplo:
-- Solo el nombre del archivo: 'tuki.jpg'
-- O la ruta relativa: 'imagenes/tuki.jpg'
ALTER TABLE Animales
ADD COLUMN imagen VARCHAR(255);

-- Validación de peligrosidad
ALTER TABLE Animales
ADD CONSTRAINT chk_peligrosidad CHECK (peligrosidad BETWEEN 1 AND 5);

-- Validación de edad
ALTER TABLE Animales
ADD CONSTRAINT chk_edad CHECK (edad >= 0);

-- Validación de peso
ALTER TABLE Animales
ADD CONSTRAINT chk_peso CHECK (peso >= 0);

ALTER TABLE Animales
MODIFY tamano ENUM('Pequeno', 'Mediano', 'Grande');

-- ========================================
-- Tabla de vacunas aplicadas por animal
-- ========================================
CREATE TABLE Vacunas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    id_animal INT,
    tipo VARCHAR(100),
    fecha_aplicacion DATE,
    FOREIGN KEY (id_animal) REFERENCES Animales(id)
        ON DELETE CASCADE
);

-- ========================================
-- Historial médico por animal
-- ========================================
CREATE TABLE Historial_Medico (
    id INT PRIMARY KEY AUTO_INCREMENT,
    id_animal INT,
    anotaciones TEXT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_animal) REFERENCES Animales(id)
        ON DELETE CASCADE
);

-- ========================================
-- Registro de adopciones
-- ========================================
CREATE TABLE Adopciones (
    id INT PRIMARY KEY AUTO_INCREMENT,
    id_animal INT,
    fecha_adopcion DATE,
    adoptante_nombre VARCHAR(100),
    FOREIGN KEY (id_animal) REFERENCES Animales(id)
        ON DELETE CASCADE
);

-- ========================================
-- Registro de eutanasias
-- ========================================
CREATE TABLE Eutanasias (
    id INT PRIMARY KEY AUTO_INCREMENT,
    id_animal INT,
    fecha_eutanasia DATE,
    motivo TEXT,
    FOREIGN KEY (id_animal) REFERENCES Animales(id)
        ON DELETE CASCADE
);

-- ========================================
-- Reingreso de animales previamente adoptados
-- ========================================
CREATE TABLE Reingresos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    id_animal INT,
    fecha DATE,
    motivo TEXT,
    FOREIGN KEY (id_animal) REFERENCES Animales(id)
        ON DELETE CASCADE
);

-- ========================================
-- Tabla de usuarios (para inicio de sesión)
-- ========================================
CREATE TABLE Usuarios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    usuario VARCHAR(50) UNIQUE,
    contrasena VARCHAR(100)
    -- En producción, deberías guardar contrasenas cifradas
);

ALTER TABLE Usuarios
ADD COLUMN rol ENUM('admin', 'trabajador') DEFAULT 'trabajador';



-- Vistas

-- ========================================
-- Vista: Inventario de mascotas activas (no adoptadas ni dadas de baja)
-- ========================================
CREATE VIEW VistaInventarioMascotas AS
SELECT id, nombre, edad, raza, tamano, vacunado, sexo, estatus
FROM Animales
WHERE estatus = 'Disponible';

-- ========================================
-- Vista: Catálogo de mascotas (para adopción)
-- ========================================
CREATE VIEW VistaCatalogo AS
SELECT id, nombre, raza, tamano
FROM Animales
WHERE estatus = 'Disponible';

-- ========================================
-- Vista: Mascotas adoptadas
-- ========================================
CREATE VIEW VistaAdoptados AS
SELECT a.id, a.nombre, a.raza, ad.fecha_adopcion, ad.adoptante_nombre
FROM Animales a
JOIN Adopciones ad ON a.id = ad.id_animal
WHERE a.estatus = 'Adoptado';

-- ========================================
-- Vista: Cupo actual del albergue
-- ========================================
CREATE VIEW VistaCupoActual AS
SELECT COUNT(*) AS mascotas_en_albergue
FROM Animales
WHERE estatus = 'Disponible' OR estatus = 'Reingresado';

-- ========================================
-- Vista: Historial médico completo
-- ========================================
CREATE VIEW VistaHistorialMedico AS
SELECT a.nombre, h.anotaciones, h.fecha_registro
FROM Historial_Medico h
JOIN Animales a ON h.id_animal = a.id;

-- Procedimientos

-- ========================================
-- Registar nueva mascota
-- ========================================
DELIMITER $$

CREATE PROCEDURE RegistrarMascota (
    IN p_nombre VARCHAR(50),
    IN p_edad INT,
    IN p_raza VARCHAR(50),
    IN p_tamano VARCHAR(20),
    IN p_peso DECIMAL(5,2),
    IN p_vacunado BOOLEAN,
    IN p_castrado BOOLEAN,
    IN p_enfermo BOOLEAN,
    IN p_sexo CHAR(1),
    IN p_peligrosidad TINYINT,
    IN p_anotaciones TEXT
)
BEGIN
    INSERT INTO Animales (nombre, edad, raza, tamano, peso, vacunado, castrado, enfermo, sexo, peligrosidad, anotaciones, estatus)
    VALUES (p_nombre, p_edad, p_raza, p_tamano, p_peso, p_vacunado, p_castrado, p_enfermo, p_sexo, p_peligrosidad, p_anotaciones, 'Disponible');
END $$

DELIMITER ;

-- ------------------------------------------

DROP PROCEDURE IF EXISTS RegistrarMascota;
DELIMITER $$

CREATE PROCEDURE RegistrarMascota (
    IN p_nombre VARCHAR(50),
    IN p_edad INT,
    IN p_raza VARCHAR(50),
    IN p_tamano VARCHAR(20),
    IN p_peso DECIMAL(5,2),
    IN p_vacunado BOOLEAN,
    IN p_castrado BOOLEAN,
    IN p_enfermo BOOLEAN,
    IN p_sexo CHAR(1),
    IN p_peligrosidad TINYINT,
    IN p_anotaciones TEXT,
    IN p_imagen VARCHAR(255)
)
BEGIN
    INSERT INTO Animales (
        nombre, edad, raza, tamano, peso, vacunado, castrado,
        enfermo, sexo, peligrosidad, anotaciones, estatus, imagen
    )
    VALUES (
        p_nombre, p_edad, p_raza, p_tamano, p_peso, p_vacunado, p_castrado,
        p_enfermo, p_sexo, p_peligrosidad, p_anotaciones, 'Disponible', p_imagen
    );
END $$

DELIMITER ;

-- ------------------------------------------------------------

-- ========================================
-- Editar mascota
-- ========================================
DELIMITER $$

CREATE PROCEDURE EditarMascota (
    IN p_id INT,
    IN p_nombre VARCHAR(50),
    IN p_edad INT,
    IN p_raza VARCHAR(50),
    IN p_tamano VARCHAR(20),
    IN p_peso DECIMAL(5,2),
    IN p_vacunado BOOLEAN,
    IN p_castrado BOOLEAN,
    IN p_enfermo BOOLEAN,
    IN p_sexo CHAR(1),
    IN p_peligrosidad TINYINT,
    IN p_anotaciones TEXT
)
BEGIN
    UPDATE Animales
    SET nombre = p_nombre,
        edad = p_edad,
        raza = p_raza,
        tamano = p_tamano,
        peso = p_peso,
        vacunado = p_vacunado,
        castrado = p_castrado,
        enfermo = p_enfermo,
        sexo = p_sexo,
        peligrosidad = p_peligrosidad,
        anotaciones = p_anotaciones
    WHERE id = p_id;
END $$

DELIMITER ;

-- ---------------------------------------------------

DROP PROCEDURE IF EXISTS EditarMascota;
DELIMITER $$

CREATE PROCEDURE EditarMascota (
    IN p_id INT,
    IN p_nombre VARCHAR(50),
    IN p_edad INT,
    IN p_raza VARCHAR(50),
    IN p_tamano VARCHAR(20),
    IN p_peso DECIMAL(5,2),
    IN p_vacunado BOOLEAN,
    IN p_castrado BOOLEAN,
    IN p_enfermo BOOLEAN,
    IN p_sexo CHAR(1),
    IN p_peligrosidad TINYINT,
    IN p_anotaciones TEXT,
    IN p_imagen VARCHAR(255)
)
BEGIN
    UPDATE Animales
    SET nombre = p_nombre,
        edad = p_edad,
        raza = p_raza,
        tamano = p_tamano,
        peso = p_peso,
        vacunado = p_vacunado,
        castrado = p_castrado,
        enfermo = p_enfermo,
        sexo = p_sexo,
        peligrosidad = p_peligrosidad,
        anotaciones = p_anotaciones,
        imagen = p_imagen
    WHERE id = p_id;
END $$

DELIMITER ;

-- ------------------------------------------------

-- ========================================
-- Registar adopcion
-- ========================================
DELIMITER $$

CREATE PROCEDURE RegistrarAdopcion (
    IN p_id_animal INT,
    IN p_fecha DATE,
    IN p_adoptante_nombre VARCHAR(100)
)
BEGIN
    INSERT INTO Adopciones (id_animal, fecha_adopcion, adoptante_nombre)
    VALUES (p_id_animal, p_fecha, p_adoptante_nombre);

    UPDATE Animales
    SET estatus = 'Adoptado'
    WHERE id = p_id_animal;
END $$

DELIMITER ;

-- ========================================
-- Registrar Eutnasia
-- ========================================
DELIMITER $$

CREATE PROCEDURE RegistrarEutanasia (
    IN p_id_animal INT,
    IN p_fecha DATE,
    IN p_motivo TEXT
)
BEGIN
    INSERT INTO Eutanasias (id_animal, fecha_eutanasia, motivo)
    VALUES (p_id_animal, p_fecha, p_motivo);

    UPDATE Animales
    SET estatus = 'Eutanasia'
    WHERE id = p_id_animal;
END $$

DELIMITER ;

-- ========================================
-- Reingresar mascota
-- ========================================
DELIMITER $$

CREATE PROCEDURE ReingresarMascota (
    IN p_id_animal INT,
    IN p_fecha DATE,
    IN p_motivo TEXT
)
BEGIN
    INSERT INTO Reingresos (id_animal, fecha, motivo)
    VALUES (p_id_animal, p_fecha, p_motivo);

    UPDATE Animales
    SET estatus = 'Reingresado'
    WHERE id = p_id_animal;
END $$

DELIMITER ;

-- ========================================
-- Eliminar trabajador (usuario)
-- ========================================
DROP PROCEDURE IF EXISTS EliminarTrabajador;
DELIMITER $$

CREATE PROCEDURE EliminarTrabajador(
    IN p_id INT
)
BEGIN
    DELETE FROM Usuarios WHERE id = p_id;
END $$
DELIMITER ;

-- ========================================
-- Agregar usuario
-- ========================================
DELIMITER $$

CREATE PROCEDURE AgregarUsuario (
    IN p_usuario VARCHAR(50),
    IN p_contrasena VARCHAR(100)
)
BEGIN
    INSERT INTO Usuarios (usuario, contrasena)
    VALUES (p_usuario, p_contrasena);
END $$

DELIMITER ;

-- --------------------------------------------

DROP PROCEDURE IF EXISTS AgregarUsuario;
DELIMITER $$

CREATE PROCEDURE AgregarUsuario (
    IN p_usuario VARCHAR(50),
    IN p_contrasena VARCHAR(100),
    IN p_rol ENUM('admin', 'trabajador')
)
BEGIN
    INSERT INTO Usuarios (usuario, contrasena, rol)
    VALUES (p_usuario, p_contrasena, p_rol);
END $$

DELIMITER ;


-- ========================================
-- Validar usuario (autenticacion)
-- ========================================
DELIMITER $$

CREATE PROCEDURE ValidarUsuario (
    IN p_usuario VARCHAR(50)
)
BEGIN
    SELECT id, contrasena
    FROM Usuarios
    WHERE usuario = p_usuario;
END $$

DELIMITER ;

-- --------------------------------------------

DROP PROCEDURE IF EXISTS ValidarUsuario;
DELIMITER $$

CREATE PROCEDURE ValidarUsuario (
    IN p_usuario VARCHAR(50)
)
BEGIN
    SELECT id, contrasena, rol
    FROM Usuarios
    WHERE usuario = p_usuario;
END $$

DELIMITER ;

-- ========================================
-- Obtener cupo total
-- ========================================
DELIMITER $$

CREATE PROCEDURE ObtenerCupoActual()
BEGIN
    SELECT COUNT(*) AS cupo
    FROM Animales
    WHERE estatus IN ('Disponible', 'Reingresado');
END $$

DELIMITER ;

-- ========================================
-- Registrar vacuna
-- ========================================
DELIMITER $$

CREATE PROCEDURE RegistrarVacuna (
    IN p_id_animal INT,
    IN p_tipo VARCHAR(100),
    IN p_fecha DATE
)
BEGIN
    INSERT INTO Vacunas (id_animal, tipo, fecha_aplicacion)
    VALUES (p_id_animal, p_tipo, p_fecha);
END $$

DELIMITER ;

-- ========================================
-- Registrar historial medico
-- ========================================
DELIMITER $$

CREATE PROCEDURE RegistrarHistorialMedico (
    IN p_id_animal INT,
    IN p_anotaciones TEXT
)
BEGIN
    INSERT INTO Historial_Medico (id_animal, anotaciones)
    VALUES (p_id_animal, p_anotaciones);
END $$

DELIMITER ;

-- ========================================
-- Eliminar mascota (baja directa)
-- opción administrativa para borrar mascotas sin eutanasia/adopción/reingreso.
-- ========================================
DELIMITER $$

CREATE PROCEDURE EliminarMascota (
    IN p_id INT
)
BEGIN
    DELETE FROM Animales WHERE id = p_id;
END $$

DELIMITER ;

-- ---------------------------------------------

DROP PROCEDURE IF EXISTS EliminarMascota;
DELIMITER $$

CREATE PROCEDURE EliminarMascota (
    IN p_id INT
)
BEGIN
    -- Eliminar primero los registros relacionados (en orden correcto)
    DELETE FROM Vacunas WHERE id_animal = p_id;
    DELETE FROM Historial_Medico WHERE id_animal = p_id;
    DELETE FROM Adopciones WHERE id_animal = p_id;
    DELETE FROM Eutanasias WHERE id_animal = p_id;
    DELETE FROM Reingresos WHERE id_animal = p_id;

    -- Finalmente eliminar la mascota
    DELETE FROM Animales WHERE id = p_id;
END $$

DELIMITER ;

-- ========================================
-- Cambiar contrasena
-- Para permitir recuperación o cambio de contrasena desde un panel de administración.
-- ========================================
DELIMITER $$

CREATE PROCEDURE CambiarContrasena (
    IN p_id INT,
    IN p_nueva_contrasena VARCHAR(100)
)
BEGIN
    UPDATE Usuarios
    SET contrasena = p_nueva_contrasena
    WHERE id = p_id;
END $$

DELIMITER ;

-- ========================================
-- Buscar mascotas por nombre, raza o estatus
-- Para usar en la interfaz de “Buscar” del catálogo o inventario.
-- ========================================
DELIMITER $$

CREATE PROCEDURE BuscarMascotas (
    IN p_filtro VARCHAR(50)
)
BEGIN
    SELECT *
    FROM Animales
    WHERE nombre LIKE CONCAT('%', p_filtro, '%')
       OR raza LIKE CONCAT('%', p_filtro, '%')
       OR estatus = p_filtro;
END $$

DELIMITER ;

-- ========================================
-- Listar vacunas de un animal
-- Detalle completo de vacunas por ID de mascota.
-- ========================================
DELIMITER $$

CREATE PROCEDURE ListarVacunasAnimal (
    IN p_id_animal INT
)
BEGIN
    SELECT tipo, fecha_aplicacion
    FROM Vacunas
    WHERE id_animal = p_id_animal;
END $$

DELIMITER ;

-- ========================================
-- Eliminar adopción y restaurar estado
-- Si se cometió un error o si se cancela la adopción.
-- ========================================
DELIMITER $$

CREATE PROCEDURE EliminarAdopcion (
    IN p_id INT
)
BEGIN
    DECLARE v_id_animal INT;

    SELECT id_animal INTO v_id_animal FROM Adopciones WHERE id = p_id;

    DELETE FROM Adopciones WHERE id = p_id;

    UPDATE Animales
    SET estatus = 'Disponible'
    WHERE id = v_id_animal;
END $$

DELIMITER ;

-- ========================================
-- Obtener animales por estatus
-- Para filtrar mascotas según estado actual.
-- ========================================
DELIMITER $$

CREATE PROCEDURE ObtenerAnimalesPorEstatus (
    IN p_estatus ENUM('Disponible', 'Adoptado', 'Eutanasia', 'Reingresado', 'Sin estatus')
)
BEGIN
    SELECT * FROM Animales
    WHERE estatus = p_estatus;
END $$

DELIMITER ;

-- ========================================
-- Boton cupo
-- ========================================
DROP PROCEDURE IF EXISTS ObtenerCupoDetalle;
DELIMITER $$

CREATE PROCEDURE ObtenerCupoDetalle()
BEGIN
    DECLARE total INT;
    DECLARE mensaje VARCHAR(100);
    DECLARE color VARCHAR(10);

    SELECT COUNT(*) INTO total
    FROM Animales
    WHERE estatus IN ('Disponible', 'Reingresado');

    IF total < 80 THEN
        SET mensaje = CONCAT('Hay ', total, ' mascotas en el albergue');
        SET color = 'verde';
    ELSEIF total >= 80 AND total < 90 THEN
        SET mensaje = 'Regula la recolección de perros';
        SET color = 'amarillo';
    ELSEIF total >= 90 AND total < 100 THEN
        SET mensaje = 'No adoptar casi llega al límite, quedan pocos cupos disponibles';
        SET color = 'naranja';
    ELSE
        SET mensaje = 'No adoptar no hay cupo disponible';
        SET color = 'rojo';
    END IF;

    SELECT total AS cupo, mensaje, color;
END $$

DELIMITER ;

-- ========================================
-- Indices
-- ========================================

-- Índices para Animales
CREATE INDEX idx_nombre_animales ON Animales(nombre);
CREATE INDEX idx_raza_animales ON Animales(raza);
CREATE INDEX idx_estatus_animales ON Animales(estatus);

-- Índices para Usuarios
CREATE UNIQUE INDEX idx_usuario_unico ON Usuarios(usuario);
CREATE INDEX idx_rol_usuarios ON Usuarios(rol);

-- Índices para Adopciones
CREATE INDEX idx_adopciones_animal ON Adopciones(id_animal);
CREATE INDEX idx_adoptante_nombre ON Adopciones(adoptante_nombre);

-- Índices para Vacunas
CREATE INDEX idx_vacunas_animal ON Vacunas(id_animal);
CREATE INDEX idx_tipo_vacuna ON Vacunas(tipo);

-- Índices para Historial Médico
CREATE INDEX idx_historial_animal ON Historial_Medico(id_animal);

-- Índices para Eutanasias y Reingresos
CREATE INDEX idx_eutanasias_animal ON Eutanasias(id_animal);
CREATE INDEX idx_reingresos_animal ON Reingresos(id_animal);

-- Índices para búsquedas comunes
CREATE INDEX idx_animales_nombre ON Animales(nombre);
CREATE INDEX idx_animales_estatus ON Animales(estatus);
CREATE INDEX idx_animales_raza ON Animales(raza);

-- Eliminar duplicados en Animales
DROP INDEX idx_nombre_animales ON Animales;
DROP INDEX idx_raza_animales ON Animales;
DROP INDEX idx_estatus_animales ON Animales;
