CREATE DATABASE IF NOT EXISTS `app_programa` 
DEFAULT CHARACTER SET utf8mb4 
COLLATE utf8mb4_general_ci;

USE app_programa;
CREATE TABLE IF NOT EXISTS app_programa.usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO app_programa.usuarios (usuario, password_hash) VALUES ('Alfredo', '5678');
INSERT INTO app_programa.usuarios (usuario, password_hash) VALUES ('Carlos', '1234');
LOAD DATA INFILE 'C:/Users/risis/Desktop/Programación/nuevos_usuarios.csv'
INTO TABLE app_programa.usuarios
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- SELECT * FROM app_programa.usuarios
(
    SELECT "usuario", "password_hash"
)
UNION ALL
(
    SELECT usuario, password_hash FROM app_programa.usuarios
)

INTO OUTFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/usuarios2.csv'
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n';

SHOW VARIABLES LIKE 'secure_file_priv';

-- Hola mundo 
SELECT * FROM app_programa.usuarios;