# 🗄️ Diagrama de Entidad-Relación (ER) - Base de Datos Colegio

Este documento describe la estructura de la base de datos y las relaciones entre entidades.

---

## 📊 Diagrama Entidad-Relación

```mermaid
erDiagram
    ESTUDIANTES {
        int id_estudiante PK
        string nombre
        string apellido
        date fecha_nacimiento
        string email UK
        string telefono
        text direccion
        date fecha_inscripcion
        enum estado
    }
    
    PROFESORES {
        int id_profesor PK
        string nombre
        string apellido
        string especialidad
        string email UK
        string telefono
        date fecha_contratacion
        enum estado
    }
    
    MATERIAS {
        int id_materia PK
        string nombre_materia
        text descripcion
        int creditos
        string semestre
        int profesor_asignado FK
    }
    
    INSCRIPCIONES {
        int id_inscripcion PK
        int id_estudiante FK
        int id_materia FK
        date fecha_inscripcion
        enum estado
    }
    
    CALIFICACIONES {
        int id_calificacion PK
        int id_inscripcion FK
        decimal nota_parcial1
        decimal nota_parcial2
        decimal nota_final
        text observaciones
        date fecha_calificacion
    }
    
    ESTUDIANTES ||--o{ INSCRIPCIONES : "tiene"
    MATERIAS ||--o{ INSCRIPCIONES : "tiene"
    PROFESORES ||--o{ MATERIAS : "imparte"
    INSCRIPCIONES ||--o| CALIFICACIONES : "tiene"
```

---

## 📋 Descripción de Entidades

### 1. ESTUDIANTES

**Descripción:** Almacena información de los estudiantes del colegio.

**Atributos:**
- `id_estudiante` (PK, AUTO_INCREMENT): Identificador único del estudiante
- `nombre` (VARCHAR(100), NOT NULL): Nombre del estudiante
- `apellido` (VARCHAR(100), NOT NULL): Apellido del estudiante
- `fecha_nacimiento` (DATE, NOT NULL): Fecha de nacimiento
- `email` (VARCHAR(100), UNIQUE): Correo electrónico (único)
- `telefono` (VARCHAR(20)): Número de teléfono
- `direccion` (TEXT): Dirección de residencia
- `fecha_inscripcion` (DATE, DEFAULT CURRENT_DATE): Fecha de inscripción al colegio
- `estado` (ENUM): Estado del estudiante ('Activo', 'Inactivo', 'Graduado')

**Relaciones:**
- Uno a muchos con INSCRIPCIONES (un estudiante puede tener múltiples inscripciones)

---

### 2. PROFESORES

**Descripción:** Almacena información de los profesores del colegio.

**Atributos:**
- `id_profesor` (PK, AUTO_INCREMENT): Identificador único del profesor
- `nombre` (VARCHAR(100), NOT NULL): Nombre del profesor
- `apellido` (VARCHAR(100), NOT NULL): Apellido del profesor
- `especialidad` (VARCHAR(100)): Área de especialización
- `email` (VARCHAR(100), UNIQUE): Correo electrónico (único)
- `telefono` (VARCHAR(20)): Número de teléfono
- `fecha_contratacion` (DATE, DEFAULT CURRENT_DATE): Fecha de contratación
- `estado` (ENUM): Estado del profesor ('Activo', 'Inactivo')

**Relaciones:**
- Uno a muchos con MATERIAS (un profesor puede impartir múltiples materias)

---

### 3. MATERIAS

**Descripción:** Almacena información de las materias/cursos del colegio.

**Atributos:**
- `id_materia` (PK, AUTO_INCREMENT): Identificador único de la materia
- `nombre_materia` (VARCHAR(100), NOT NULL): Nombre de la materia
- `descripcion` (TEXT): Descripción del contenido
- `creditos` (INT, DEFAULT 3): Número de créditos
- `semestre` (VARCHAR(20)): Semestre al que pertenece
- `profesor_asignado` (FK): Referencia al profesor que imparte la materia

**Relaciones:**
- Muchos a uno con PROFESORES (una materia es impartida por un profesor)
- Uno a muchos con INSCRIPCIONES (una materia puede tener múltiples inscripciones)

---

### 4. INSCRIPCIONES

**Descripción:** Tabla de relación entre estudiantes y materias. Representa la inscripción de un estudiante en una materia.

**Atributos:**
- `id_inscripcion` (PK, AUTO_INCREMENT): Identificador único de la inscripción
- `id_estudiante` (FK): Referencia al estudiante
- `id_materia` (FK): Referencia a la materia
- `fecha_inscripcion` (DATE, DEFAULT CURRENT_DATE): Fecha de inscripción
- `estado` (ENUM): Estado de la inscripción ('Inscrito', 'Aprobado', 'Reprobado', 'Pendiente')

**Relaciones:**
- Muchos a uno con ESTUDIANTES (una inscripción pertenece a un estudiante)
- Muchos a uno con MATERIAS (una inscripción pertenece a una materia)
- Uno a uno con CALIFICACIONES (una inscripción puede tener una calificación)

**Notas:**
- Esta tabla implementa una relación muchos a muchos entre ESTUDIANTES y MATERIAS
- El estado de la inscripción indica si el estudiante aprobó, reprobó, está inscrito o pendiente

---

### 5. CALIFICACIONES

**Descripción:** Almacena las calificaciones de los estudiantes en las materias inscritas.

**Atributos:**
- `id_calificacion` (PK, AUTO_INCREMENT): Identificador único de la calificación
- `id_inscripcion` (FK): Referencia a la inscripción (estudiante-materia)
- `nota_parcial1` (DECIMAL(4,2), CHECK 0-20): Nota del primer parcial
- `nota_parcial2` (DECIMAL(4,2), CHECK 0-20): Nota del segundo parcial
- `nota_final` (DECIMAL(4,2), GENERATED): Promedio calculado automáticamente
- `observaciones` (TEXT): Comentarios adicionales
- `fecha_calificacion` (DATE, DEFAULT CURRENT_DATE): Fecha de registro de la calificación

**Relaciones:**
- Muchos a uno con INSCRIPCIONES (una calificación pertenece a una inscripción)

**Notas:**
- `nota_final` es un campo calculado: `(nota_parcial1 + nota_parcial2) / 2`
- Las notas están limitadas entre 0 y 20 mediante CHECK constraints
- Si alguna nota parcial es NULL, la nota final será NULL

---

## 🔗 Relaciones Detalladas

### Relación ESTUDIANTES ↔ INSCRIPCIONES

**Tipo:** Uno a Muchos (1:N)

**Cardinalidad:**
- Un estudiante puede tener **múltiples** inscripciones
- Una inscripción pertenece a **un solo** estudiante

**Foreign Key:** `INSCRIPCIONES.id_estudiante` → `ESTUDIANTES.id_estudiante`

---

### Relación MATERIAS ↔ INSCRIPCIONES

**Tipo:** Uno a Muchos (1:N)

**Cardinalidad:**
- Una materia puede tener **múltiples** inscripciones
- Una inscripción pertenece a **una sola** materia

**Foreign Key:** `INSCRIPCIONES.id_materia` → `MATERIAS.id_materia`

---

### Relación PROFESORES ↔ MATERIAS

**Tipo:** Uno a Muchos (1:N)

**Cardinalidad:**
- Un profesor puede impartir **múltiples** materias
- Una materia es impartida por **un solo** profesor

**Foreign Key:** `MATERIAS.profesor_asignado` → `PROFESORES.id_profesor`

**Nota:** Una materia puede no tener profesor asignado (NULL permitido)

---

### Relación INSCRIPCIONES ↔ CALIFICACIONES

**Tipo:** Uno a Uno (1:1)

**Cardinalidad:**
- Una inscripción puede tener **una** calificación
- Una calificación pertenece a **una sola** inscripción

**Foreign Key:** `CALIFICACIONES.id_inscripcion` → `INSCRIPCIONES.id_inscripcion`

**Nota:** No todas las inscripciones tienen calificación (relación opcional)

---

## 📈 Diagrama de Relaciones Completo

```mermaid
graph TB
    subgraph "Entidades Principales"
        E[ESTUDIANTES]
        P[PROFESORES]
        M[MATERIAS]
    end
    
    subgraph "Tablas de Relación"
        I[INSCRIPCIONES]
        C[CALIFICACIONES]
    end
    
    E -->|"1:N<br/>tiene"| I
    M -->|"1:N<br/>tiene"| I
    P -->|"1:N<br/>imparte"| M
    I -->|"1:1<br/>tiene"| C
    
    style E fill:#e1f5ff
    style P fill:#fff4e1
    style M fill:#e8f5e9
    style I fill:#f3e5f5
    style C fill:#fce4ec
```

---

## 🔍 Consultas Relacionales Comunes

### Consulta 1: Estudiantes con sus materias inscritas

```sql
SELECT e.nombre, e.apellido, m.nombre_materia, i.estado
FROM estudiantes e
JOIN inscripciones i ON e.id_estudiante = i.id_estudiante
JOIN materias m ON i.id_materia = m.id_materia;
```

**Relaciones utilizadas:**
- ESTUDIANTES → INSCRIPCIONES → MATERIAS

---

### Consulta 2: Calificaciones con información completa

```sql
SELECT e.nombre, e.apellido, m.nombre_materia, 
       c.nota_parcial1, c.nota_parcial2, c.nota_final
FROM calificaciones c
JOIN inscripciones i ON c.id_inscripcion = i.id_inscripcion
JOIN estudiantes e ON i.id_estudiante = e.id_estudiante
JOIN materias m ON i.id_materia = m.id_materia;
```

**Relaciones utilizadas:**
- CALIFICACIONES → INSCRIPCIONES → ESTUDIANTES
- CALIFICACIONES → INSCRIPCIONES → MATERIAS

---

### Consulta 3: Profesores con sus materias

```sql
SELECT p.nombre, p.apellido, m.nombre_materia
FROM profesores p
LEFT JOIN materias m ON p.id_profesor = m.profesor_asignado;
```

**Relaciones utilizadas:**
- PROFESORES → MATERIAS (LEFT JOIN para incluir profesores sin materias)

---

### Consulta 4: Estudiantes reprobados por materia

```sql
SELECT e.nombre, e.apellido, m.nombre_materia
FROM estudiantes e
JOIN inscripciones i ON e.id_estudiante = i.id_estudiante
JOIN materias m ON i.id_materia = m.id_materia
WHERE i.estado = 'Reprobado';
```

**Relaciones utilizadas:**
- ESTUDIANTES → INSCRIPCIONES → MATERIAS

---

## 📊 Estadísticas de la Base de Datos

### Datos de Ejemplo Incluidos

- **15 Estudiantes** con información completa
- **8 Profesores** con especialidades
- **10 Materias** de diferentes semestres
- **25 Inscripciones** relacionando estudiantes con materias
- **20 Calificaciones** de ejemplo

### Cardinalidades Reales

- Un estudiante puede estar inscrito en **múltiples materias** (promedio: ~1.7 materias por estudiante)
- Una materia puede tener **múltiples estudiantes** (promedio: ~2.5 estudiantes por materia)
- Un profesor puede impartir **múltiples materias** (promedio: ~1.25 materias por profesor)
- Una inscripción puede tener **una calificación** (80% de las inscripciones tienen calificación)

---

## 🔐 Restricciones y Validaciones

### Restricciones de Integridad Referencial

1. **Foreign Keys:**
   - `MATERIAS.profesor_asignado` → `PROFESORES.id_profesor`
   - `INSCRIPCIONES.id_estudiante` → `ESTUDIANTES.id_estudiante`
   - `INSCRIPCIONES.id_materia` → `MATERIAS.id_materia`
   - `CALIFICACIONES.id_inscripcion` → `INSCRIPCIONES.id_inscripcion`

2. **Unique Constraints:**
   - `ESTUDIANTES.email` (único)
   - `PROFESORES.email` (único)

3. **Check Constraints:**
   - `CALIFICACIONES.nota_parcial1`: Entre 0 y 20
   - `CALIFICACIONES.nota_parcial2`: Entre 0 y 20

4. **Generated Columns:**
   - `CALIFICACIONES.nota_final`: Calculada automáticamente

---

## 📝 Notas de Diseño

### Decisiones de Diseño

1. **Tabla INSCRIPCIONES como tabla intermedia:**
   - Permite relación muchos a muchos entre estudiantes y materias
   - Almacena estado de la inscripción (Aprobado/Reprobado)
   - Facilita consultas de rendimiento académico

2. **Campo nota_final calculado:**
   - Evita inconsistencias en cálculos
   - Se actualiza automáticamente cuando cambian las notas parciales
   - Reduce errores manuales

3. **Estado en múltiples entidades:**
   - Permite control de activación/desactivación de registros
   - Facilita consultas de registros activos
   - Permite mantener historial sin eliminar datos

4. **Email único:**
   - Previene duplicados de estudiantes/profesores
   - Facilita búsquedas y validaciones
   - Útil para comunicación

---

## 🎯 Casos de Uso Soportados

La estructura de la base de datos soporta:

✅ Consultas de estudiantes (listar, filtrar, contar)
✅ Consultas de profesores y sus materias
✅ Consultas de materias y estudiantes inscritos
✅ Consultas de calificaciones y promedios
✅ Identificación de estudiantes reprobados
✅ Cálculo de promedios generales y por estudiante
✅ Consultas de top estudiantes (mejores/peores)
✅ Filtros por fecha de nacimiento
✅ Filtros por estado (activo/inactivo)
✅ Inserción de nuevos estudiantes, profesores y materias
✅ Actualización de datos existentes

---

*Última actualización: Basado en el esquema actual de la base de datos*

