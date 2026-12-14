-- Script de base de datos (PostgreSQL)

-- 1. Crear la base de datos
CREATE DATABASE api_matrices;

-- 2. Conectarse a la base api_matrices y ejecutar lo siguiente

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

-- Usuarios de prueba (contraseñas guardadas con bcrypt)
-- admin  / Admin123*
-- alumno / Alumno123*
INSERT INTO usuarios (username, password_hash) VALUES
('admin', '$2b$12$6iN1dOJVo7ju2Wtp6dK3weWJ6iizt.Hla.6RVLczOOIcVXf37DnUK'),
('alumno', '$2b$12$fgY.hqPoLqVCyiYBYVRyS.kl1Kt3.7m7QU2rokhKphXK5iJaP8Mkm');

SELECT * FROM usuarios;
