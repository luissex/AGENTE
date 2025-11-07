-- ===========================================
-- SCRIPT PARA CREAR BASE DE DATOS DE COLEGIO
-- MySQL Workbench - Base de datos escolar
-- ===========================================

-- 1. Crear la base de datos
CREATE DATABASE IF NOT EXISTS colegio_db;
USE colegio_db;

-- ===========================================
-- 2. CREAR TABLAS
-- ===========================================

-- Tabla de Estudiantes
CREATE TABLE estudiantes (
    id_estudiante INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    email VARCHAR(100) UNIQUE,
    telefono VARCHAR(20),
    direccion TEXT,
    fecha_inscripcion DATE DEFAULT CURRENT_DATE,
    estado ENUM('Activo', 'Inactivo', 'Graduado') DEFAULT 'Activo'
);

-- Tabla de Profesores
CREATE TABLE profesores (
    id_profesor INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    especialidad VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    telefono VARCHAR(20),
    fecha_contratacion DATE DEFAULT CURRENT_DATE,
    estado ENUM('Activo', 'Inactivo') DEFAULT 'Activo'
);

-- Tabla de Materias
CREATE TABLE materias (
    id_materia INT PRIMARY KEY AUTO_INCREMENT,
    nombre_materia VARCHAR(100) NOT NULL,
    descripcion TEXT,
    creditos INT DEFAULT 3,
    semestre VARCHAR(20),
    profesor_asignado INT,
    FOREIGN KEY (profesor_asignado) REFERENCES profesores(id_profesor)
);

-- Tabla de Inscripciones (relación estudiante-materia)
CREATE TABLE inscripciones (
    id_inscripcion INT PRIMARY KEY AUTO_INCREMENT,
    id_estudiante INT,
    id_materia INT,
    fecha_inscripcion DATE DEFAULT CURRENT_DATE,
    estado ENUM('Inscrito', 'Aprobado', 'Reprobado', 'Pendiente') DEFAULT 'Inscrito',
    FOREIGN KEY (id_estudiante) REFERENCES estudiantes(id_estudiante),
    FOREIGN KEY (id_materia) REFERENCES materias(id_materia)
);

-- Tabla de Calificaciones
CREATE TABLE calificaciones (
    id_calificacion INT PRIMARY KEY AUTO_INCREMENT,
    id_inscripcion INT,
    nota_parcial1 DECIMAL(4,2) CHECK (nota_parcial1 >= 0 AND nota_parcial1 <= 20),
    nota_parcial2 DECIMAL(4,2) CHECK (nota_parcial2 >= 0 AND nota_parcial2 <= 20),
    nota_final DECIMAL(4,2) GENERATED ALWAYS AS (
        CASE 
            WHEN nota_parcial1 IS NOT NULL AND nota_parcial2 IS NOT NULL 
            THEN (nota_parcial1 + nota_parcial2) / 2 
            ELSE NULL 
        END
    ) STORED,
    observaciones TEXT,
    fecha_calificacion DATE DEFAULT CURRENT_DATE,
    FOREIGN KEY (id_inscripcion) REFERENCES inscripciones(id_inscripcion)
);

-- ===========================================
-- 3. INSERTAR DATOS DE EJEMPLO
-- ===========================================

-- Insertar Estudiantes
INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento, email, telefono, direccion, estado) VALUES
('María', 'García', '2008-05-15', 'maria.garcia@email.com', '555-0101', 'Calle Principal 123, Ciudad', 'Activo'),
('Juan', 'López', '2007-11-22', 'juan.lopez@email.com', '555-0102', 'Avenida Central 456, Barrio Norte', 'Activo'),
('Ana', 'Martínez', '2008-03-10', 'ana.martinez@email.com', '555-0103', 'Calle Secundaria 789, Zona Este', 'Activo'),
('Carlos', 'Rodríguez', '2007-08-30', 'carlos.rodriguez@email.com', '555-0104', 'Boulevard Sur 101, Residencial', 'Activo'),
('Sofía', 'Hernández', '2008-12-05', 'sofia.hernandez@email.com', '555-0105', 'Avenida Norte 202, Centro', 'Activo'),
('Diego', 'Pérez', '2007-06-18', 'diego.perez@email.com', '555-0106', 'Calle Oeste 303, Barrio Obrero', 'Activo'),
('Lucía', 'Gómez', '2008-09-25', 'lucia.gomez@email.com', '555-0107', 'Ruta Principal 404, Periferia', 'Activo'),
('Miguel', 'Fernández', '2007-02-14', 'miguel.fernandez@email.com', '555-0108', 'Calle Industrial 505, Zona Fabril', 'Activo'),
('Valentina', 'Díaz', '2008-07-03', 'valentina.diaz@email.com', '555-0109', 'Avenida Comercial 606, Downtown', 'Activo'),
('Andrés', 'Moreno', '2007-10-28', 'andres.moreno@email.com', '555-0110', 'Calle Residencial 707, Lomas', 'Activo'),
('Camila', 'Ruiz', '2008-01-19', 'camila.ruiz@email.com', '555-0111', 'Boulevard Educativo 808, Campus', 'Activo'),
('Mateo', 'Alvarez', '2007-04-07', 'mateo.alvarez@email.com', '555-0112', 'Avenida Universitaria 909, Norte', 'Activo'),
('Isabella', 'Torres', '2008-11-12', 'isabella.torres@email.com', '555-0113', 'Calle Cultural 1010, Centro Histórico', 'Activo'),
('Emilio', 'Ramírez', '2007-07-30', 'emilio.ramirez@email.com', '555-0114', 'Ruta Escolar 1111, Suburbio', 'Activo'),
('Gabriela', 'Sánchez', '2008-05-08', 'gabriela.sanchez@email.com', '555-0115', 'Calle Verde 1212, Ecológica', 'Activo');

-- Insertar 8 Profesores
INSERT INTO profesores (nombre, apellido, especialidad, email, telefono, fecha_contratacion, estado) VALUES
('Roberto', 'Castillo', 'Matemáticas', 'roberto.castillo@colegio.edu', '555-0201', '2020-08-15', 'Activo'),
('Elena', 'Vargas', 'Lenguaje y Literatura', 'elena.vargas@colegio.edu', '555-0202', '2019-03-22', 'Activo'),
('Francisco', 'Ortega', 'Ciencias Naturales', 'francisco.ortega@colegio.edu', '555-0203', '2021-01-10', 'Activo'),
('Carmen', 'Navarro', 'Historia y Geografía', 'carmen.navarro@colegio.edu', '555-0204', '2018-09-05', 'Activo'),
('José', 'Mendoza', 'Educación Física', 'jose.mendoza@colegio.edu', '555-0205', '2022-02-18', 'Activo'),
('Laura', 'Cruz', 'Arte y Música', 'laura.cruz@colegio.edu', '555-0206', '2020-11-30', 'Activo'),
('Antonio', 'Ríos', 'Inglés', 'antonio.rios@colegio.edu', '555-0207', '2017-06-12', 'Activo'),
('Patricia', 'Luna', 'Informática', 'patricia.luna@colegio.edu', '555-0208', '2021-09-25', 'Activo');

-- Insertar 10 Materias
INSERT INTO materias (nombre_materia, descripcion, creditos, semestre, profesor_asignado) VALUES
('Matemáticas I', 'Álgebra básica y geometría', 4, '1er Semestre', 1),
('Lenguaje y Literatura', 'Gramática, redacción y lectura', 3, '1er Semestre', 2),
('Ciencias Naturales', 'Biología y química básica', 3, '1er Semestre', 3),
('Historia Universal', 'Historia desde la antigüedad hasta el renacimiento', 3, '1er Semestre', 4),
('Educación Física I', 'Deportes básicos y acondicionamiento físico', 2, '1er Semestre', 5),
('Matemáticas II', 'Álgebra avanzada y trigonometría', 4, '2do Semestre', 1),
('Literatura Hispanoamericana', 'Obras literarias del siglo XX', 3, '2do Semestre', 2),
('Física Básica', 'Mecánica y termodinámica introductoria', 3, '2do Semestre', 3),
('Geografía Mundial', 'Geografía física y humana', 3, '2do Semestre', 4),
('Arte Contemporáneo', 'Movimientos artísticos del siglo XX', 2, '2do Semestre', 6);

-- Insertar 25 Inscripciones (relacionando estudiantes con materias)
INSERT INTO inscripciones (id_estudiante, id_materia, estado) VALUES
(1, 1, 'Aprobado'), (1, 2, 'Aprobado'), (1, 3, 'Aprobado'), (1, 4, 'Pendiente'), (1, 5, 'Aprobado'),
(2, 1, 'Aprobado'), (2, 2, 'Reprobado'), (2, 3, 'Aprobado'), (2, 6, 'Pendiente'), (2, 7, 'Inscrito'),
(3, 1, 'Aprobado'), (3, 2, 'Aprobado'), (3, 8, 'Pendiente'), (3, 9, 'Inscrito'), (3, 10, 'Aprobado'),
(4, 6, 'Aprobado'), (4, 7, 'Pendiente'), (4, 8, 'Aprobado'), (4, 5, 'Aprobado'), (4, 4, 'Reprobado'),
(5, 1, 'Reprobado'), (5, 2, 'Aprobado'), (5, 3, 'Pendiente'), (5, 6, 'Inscrito'), (5, 7, 'Aprobado'),
(6, 8, 'Aprobado'), (6, 9, 'Pendiente'), (6, 10, 'Inscrito'), (6, 5, 'Aprobado'), (6, 4, 'Aprobado');

-- Insertar 20 Calificaciones de ejemplo
INSERT INTO calificaciones (id_inscripcion, nota_parcial1, nota_parcial2, observaciones) VALUES
(1, 18.5, 19.0, 'Excelente desempeño'),
(2, 17.0, 16.5, 'Buen trabajo en redacción'),
(3, 15.5, 16.0, 'Mejora en experimentos'),
(4, 12.0, 13.5, 'Necesita más estudio'),
(5, 19.0, 18.8, 'Participación destacada'),
(6, 16.5, 17.2, 'Progreso constante'),
(7, 14.0, 15.8, 'Mejorar ortografía'),
(8, 18.0, 17.5, 'Fórmulas bien aplicadas'),
(9, 13.2, 14.0, 'Más práctica en mapas'),
(10, 16.8, 17.3, 'Creatividad en proyectos'),
(11, 19.5, 20.0, 'Destacado en álgebra'),
(12, 15.0, 16.2, 'Buena comprensión lectora'),
(13, 17.5, 18.0, 'Experimentos exitosos'),
(14, 14.5, 15.0, 'Más atención a detalles'),
(15, 18.2, 18.8, 'Liderazgo en equipo'),
(16, 12.5, 13.0, 'Revisar fundamentos'),
(17, 16.0, 16.5, 'Progreso en análisis'),
(18, 19.0, 19.2, 'Excelente en mecánica'),
(19, 15.8, 16.3, 'Buen trabajo geográfico'),
(20, 17.0, 17.5, 'Originalidad en arte');

-- ===========================================
-- 4. CONSULTAS ÚTILES DE EJEMPLO
-- ===========================================

-- Ver todos los estudiantes activos
SELECT * FROM estudiantes WHERE estado = 'Activo';

-- Ver profesores con sus materias asignadas
SELECT p.nombre, p.apellido, m.nombre_materia 
FROM profesores p 
LEFT JOIN materias m ON p.id_profesor = m.profesor_asignado;

-- Promedio general de calificaciones
SELECT AVG(nota_final) as promedio_general 
FROM calificaciones;

-- Estudiantes con mejor promedio por materia
SELECT e.nombre, e.apellido, m.nombre_materia, c.nota_final
FROM calificaciones c
JOIN inscripciones i ON c.id_inscripcion = i.id_inscripcion
JOIN estudiantes e ON i.id_estudiante = e.id_estudiante
JOIN materias m ON i.id_materia = m.id_materia
WHERE c.nota_final >= 17.0
ORDER BY c.nota_final DESC;

-- Estudiantes reprobados en alguna materia
SELECT DISTINCT e.nombre, e.apellido, m.nombre_materia
FROM calificaciones c
JOIN inscripciones i ON c.id_inscripcion = i.id_inscripcion
JOIN estudiantes e ON i.id_estudiante = e.id_estudiante
JOIN materias m ON i.id_materia = m.id_materia
WHERE i.estado = 'Reprobado'
ORDER BY e.apellido;

-- ===========================================
-- 5. INFORMACIÓN DE LA BASE DE DATOS
-- ===========================================

-- Mostrar estructura de tablas
SHOW TABLES;

-- Contar registros en cada tabla
SELECT 'estudiantes' as tabla, COUNT(*) as registros FROM estudiantes
UNION ALL
SELECT 'profesores', COUNT(*) FROM profesores
UNION ALL
SELECT 'materias', COUNT(*) FROM materias
UNION ALL
SELECT 'inscripciones', COUNT(*) FROM inscripciones
UNION ALL
SELECT 'calificaciones', COUNT(*) FROM calificaciones;

-- ===========================================
-- INSTRUCCIONES DE USO
-- ===========================================
/*
1. Abre MySQL Workbench
2. Conéctate a tu servidor MySQL
3. Crea una nueva pestaña SQL (File > New Query Tab)
4. Copia y pega todo este script
5. Presiona Ctrl+Shift+Enter para ejecutar todo
6. Usa las consultas de ejemplo para verificar los datos
7. Para integrar con el agente de IA de Python, usa esta conexión:
   - Host: localhost
   - Database: colegio_db
   - User: tu_usuario
   - Password: tu_contraseña
*/