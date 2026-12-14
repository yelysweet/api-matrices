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
-- admin  / admin123
-- random / random123
-- adrian / adrian123
INSERT INTO usuarios (username, password_hash) VALUES
('admin', '$2b$12$3YqkN1F6wXwmUI982keyQ.I408HBwrEUtDOZGJmc9wOZ.NLvnuUz6'),
('random', '$2b$12$MBqJYhOZsaidxltfhpVNn.lFea4hO/SJ2/xWXKxZdyVdtqc50sMPy'),
('adrian', '$2b$12$Yg41R8KfIrAvAI4bxRiS4OaKuHb6RS1n3Ises6A8sOUBjgx9/ArHW');

SELECT * FROM usuarios;
