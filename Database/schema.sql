
-- =========================================
-- Schema base de datos Colegio
-- Motor: MySQL 8+
-- =========================================

CREATE DATABASE IF NOT EXISTS colegio
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE colegio;

CREATE TABLE usuario (
    id_usuario BIGINT UNSIGNED,
    usuario VARCHAR(80) NOT NULL UNIQUE,
    contrasena VARCHAR(255) NOT NULL,
    rol ENUM('estudiante', 'profesor', 'administrativo') NOT NULL,
    estado ENUM('activo', 'inactivo') DEFAULT 'activo',
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_usuario)
) ENGINE=InnoDB;

CREATE TABLE curso (
    id_curso INT UNSIGNED AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL,
    anio INT NOT NULL,
    estado ENUM('activo', 'cerrado') DEFAULT 'activo',
    PRIMARY KEY (id_curso),
    UNIQUE KEY uq_curso_anio (nombre, anio)
) ENGINE=InnoDB;

CREATE TABLE estudiante (
    id_usuario BIGINT UNSIGNED,
    id_curso INT UNSIGNED DEFAULT NULL,
    PRIMARY KEY (id_usuario),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
    FOREIGN KEY (id_curso) REFERENCES curso(id_curso)
) ENGINE=InnoDB;

CREATE TABLE profesor (
    id_usuario BIGINT UNSIGNED,
    especialidad VARCHAR(100),
    PRIMARY KEY (id_usuario),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
) ENGINE=InnoDB;

CREATE TABLE administrativo (
    id_usuario BIGINT UNSIGNED,
    cargo VARCHAR(100),
    PRIMARY KEY (id_usuario),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
) ENGINE=InnoDB;

CREATE TABLE clase (
    id_clase INT UNSIGNED AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    id_curso INT UNSIGNED NOT NULL,
    id_profesor BIGINT UNSIGNED NOT NULL,
    PRIMARY KEY (id_clase),
    FOREIGN KEY (id_curso) REFERENCES curso(id_curso),
    FOREIGN KEY (id_profesor) REFERENCES profesor(id_usuario)
) ENGINE=InnoDB;

CREATE TABLE evaluacion (
    id_evaluacion INT UNSIGNED AUTO_INCREMENT,
    id_clase INT UNSIGNED NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    porcentaje DECIMAL(5,2) DEFAULT NULL,
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_evaluacion),
    FOREIGN KEY (id_clase) REFERENCES clase(id_clase),
    CHECK (porcentaje IS NULL OR (porcentaje > 0 AND porcentaje <= 100))
) ENGINE=InnoDB;

CREATE TABLE nota (
    id_nota INT UNSIGNED AUTO_INCREMENT,
    id_estudiante BIGINT UNSIGNED NOT NULL,
    id_evaluacion INT UNSIGNED NOT NULL,
    valor DECIMAL(4,2) NOT NULL,
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_nota),
    FOREIGN KEY (id_estudiante) REFERENCES estudiante(id_usuario),
    FOREIGN KEY (id_evaluacion) REFERENCES evaluacion(id_evaluacion),
    CHECK (valor >= 0 AND valor <= 5)
) ENGINE=InnoDB;


