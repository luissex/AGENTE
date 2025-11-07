# 📋 Listado de Preguntas Soportadas por el Agente IA

Este documento lista todas las preguntas y comandos que el agente puede procesar y resolver. El agente puede manejar consultas en lenguaje natural sobre la base de datos del colegio.

---

## 📊 1. CONSULTAS BÁSICAS DE ESTUDIANTES

### Listar estudiantes
- "Muéstrame todos los estudiantes"
- "Muestrame todos los estudiantes"
- "Todos los estudiantes"
- "Listar estudiantes"
- "Ver estudiantes"
- "Estudiantes"

### Contar estudiantes
- "¿Cuántos estudiantes hay?"
- "Cuantos estudiantes"
- "Total estudiantes"
- "¿Cuántos estudiantes hay en total?"

### Estudiantes activos
- "Estudiantes activos"
- "Estudiantes que están activos"
- "Muéstrame los estudiantes activos"
- "Lista los estudiantes activos"

### Estudiantes por año de nacimiento
- "Estudiantes nacidos en 2008"
- "Alumnos nacidos después de 2007"
- "Estudiantes nacidos antes de 2009"
- "Estudiantes activos nacidos después de 2008"
- "Alumnos nacidos en 2007 o después"
- "Estudiantes nacidos a partir de 2008"
- "Estudiantes nacidos desde 2008"

---

## 👨‍🏫 2. CONSULTAS DE PROFESORES

### Listar profesores
- "Profesores"
- "Maestros"
- "Muéstrame los profesores"
- "Lista todos los profesores"
- "Ver profesores"

### Profesores sin materias asignadas
- "Profesores sin materias"
- "Profesores que no tienen materias"
- "¿Qué profesores no tienen materias?"
- "Profesores sin clases"
- "Profesores sin asignación"
- "Profesores sin asignación de materias"

### Materias de un profesor específico
- "¿Qué materias da Roberto Castillo?"
- "Materias de Elena Vargas"
- "¿Qué materias imparte [Nombre Profesor]?"
- "Materias del profesor [Nombre]"

---

## 📚 3. CONSULTAS DE MATERIAS

### Listar materias
- "Materias"
- "Asignaturas"
- "Muéstrame las materias"
- "Lista todas las materias"
- "Ver materias disponibles"

### Materias con filtros de cantidad de estudiantes
- "Materias con más de 3 estudiantes"
- "Materias con al menos 5 alumnos"
- "Materias que tienen más de 2 estudiantes"
- "¿Qué materias tienen más de 4 estudiantes?"
- "Materias con mas de 3 estudiantes"
- "Materias con al menos dos alumnos"

### Contar estudiantes en una materia
- "¿Cuántos estudiantes hay en Matemáticas?"
- "Cuantos estudiantes están asignados a Lenguaje"
- "¿Cuántos estudiantes hay en [Nombre Materia]?"
- "Cuantos estudiantes inscritos en [Materia]"

---

## 📝 4. CONSULTAS DE CALIFICACIONES Y NOTAS

### Mejores calificaciones
- "Mejores calificaciones"
- "Mejores notas"
- "Muéstrame las mejores calificaciones"
- "Calificaciones más altas"

### Estudiantes reprobados (general)
- "Estudiantes reprobados"
- "Reprobados"
- "Muéstrame los estudiantes reprobados"
- "Lista los reprobados"

### Estudiantes reprobados en una materia específica
- "Estudiantes que reprobaron Matemáticas"
- "Quienes reprobaron Lenguaje"
- "Reprobados en Matemáticas I"
- "Estudiantes que reprobaron en [Nombre Materia]"
- "Quienes reprobaron [Materia]"
- "Reprobados en [Materia]"

### Promedio general
- "Promedio"
- "Promedio general"
- "¿Cuál es el promedio general?"
- "Promedio de todas las calificaciones"

### Promedio de un estudiante específico
- "Promedio de Juan Pérez"
- "Promedio del estudiante [Nombre]"
- "Calificaciones de [Nombre Estudiante]"
- "Notas de [Nombre]"
- "Promedio de las calificaciones de [Nombre]"

### Top estudiantes (mejores/peores)
- "Top 5 mejores estudiantes"
- "Top 3 mejores"
- "5 mejores estudiantes"
- "3 peores estudiantes"
- "Mejores estudiantes"
- "Peores estudiantes"
- "Top mejores"
- "Top peores"
- "Mejor promedio"
- "Peor promedio"
- "Mejores promedios"
- "Peores promedios"
- "Top 10 mejores de calificaciones"

### Estudiantes que superan el promedio
- "Estudiantes que superan el promedio"
- "Estudiantes que superan el promedio general"
- "Quienes superan el promedio"
- "Quienes tienen mejor promedio que el promedio general"
- "Estudiantes que superan el promedio del colegio"
- "Superan el promedio general"

---

## 🔍 5. CONSULTAS GENÉRICAS CON FILTROS

### Estudiantes con filtros
- "Muéstrame estudiantes de [dirección]"
- "Estudiantes activos de [dirección]"
- "Lista estudiantes del [lugar]"

### Profesores con filtros
- "Muéstrame profesores de [especialidad]"
- "Profesores especializados en [área]"
- "Lista profesores de [especialidad]"

### Materias con filtros
- "Muéstrame materias del semestre [X]"
- "Materias de [semestre]"
- "Lista materias del [semestre]"

---

## ➕ 6. COMANDOS DE INSERCIÓN (AGREGAR DATOS)

### Agregar estudiante
- "Agrega un estudiante llamado Juan Pérez, email: juan@email.com, teléfono: 1234567890, dirección: Calle 123, fecha de nacimiento: 2008-05-15"
- "Registra un alumno de nombre María García, email: maria@email.com"
- "Inserta un estudiante llamado Carlos López, email: carlos@email.com, teléfono: 9876543210, estado: Activo"
- "Agrega estudiante nombre: Ana Martínez, apellido: Martínez, email: ana@email.com, fecha_nacimiento: 2009-03-20"

**Campos soportados:**
- nombre (requerido)
- apellido
- email
- teléfono
- dirección
- fecha_nacimiento (formato: YYYY-MM-DD)
- estado (por defecto: Activo)

### Agregar profesor
- "Agrega un profesor llamado Roberto Castillo, especialidad: Matemáticas, email: roberto@email.com"
- "Registra un docente de nombre Elena Vargas, especialidad: Lenguaje, email: elena@email.com, teléfono: 5551234"
- "Inserta un maestro llamado Luis Ramírez, especialidad: Ciencias, fecha de contratación: 2020-01-15"

**Campos soportados:**
- nombre (requerido)
- apellido
- especialidad
- email
- teléfono
- fecha_contratacion (formato: YYYY-MM-DD)
- estado (por defecto: Activo)

### Agregar materia
- "Agrega una materia llamada Física, descripción: Física básica, créditos: 4, semestre: Segundo, profesor asignado: Roberto Castillo"
- "Registra una asignatura llamada Química, créditos: 3, semestre: Tercero"
- "Inserta una materia llamada Biología, descripción: Biología general, créditos: 3, profesor asignado: Elena Vargas"

**Campos soportados:**
- nombre_materia (requerido)
- descripción
- créditos
- semestre
- profesor_asignado (nombre del profesor)

---

## ✏️ 7. COMANDOS DE ACTUALIZACIÓN (MODIFICAR DATOS)

### Actualizar datos de estudiantes
- "Modifica el nombre de Juan Pérez a Juan Carlos Pérez"
- "Cambia el email de María García a nuevo@email.com"
- "Actualiza el teléfono de Carlos López a 1111111111"
- "Modifica la dirección de Ana Martínez a Nueva Calle 456"
- "Cambia el estado de Luis Ramírez a Inactivo"
- "Actualiza la fecha de nacimiento de Pedro Sánchez a 2007-08-10"
- "Modifica la fecha de inscripción de Laura Torres a 2023-01-15"

**Campos actualizables:**
- nombre
- apellido
- email
- teléfono
- dirección
- estado
- fecha_nacimiento
- fecha_inscripcion

**Formato:**
- "Modifica/Cambia/Actualiza [campo] de [Nombre Estudiante] a/por [nuevo valor]"

### Actualizar datos de profesores
- "Modifica la especialidad del profesor Roberto Castillo a Matemáticas Avanzadas"
- "Cambia el email del profesor Elena Vargas a nuevo@email.com"
- "Actualiza el teléfono del profesor Luis Ramírez a 9999999999"
- "Modifica la fecha de contratación del profesor Carlos Méndez a 2021-06-01"
- "Cambia el estado del profesor Ana López a Inactivo"

**Campos actualizables:**
- nombre
- apellido
- especialidad
- email
- teléfono
- fecha_contratacion
- estado

**Formato:**
- "Modifica/Cambia/Actualiza [campo] del profesor [Nombre Profesor] a/por [nuevo valor]"

### Actualizar datos de materias
- "Modifica el nombre de la materia Matemáticas I a Matemáticas Avanzadas"
- "Cambia la descripción de la materia Lenguaje a Lenguaje y Literatura Avanzada"
- "Actualiza los créditos de la materia Ciencias a 5"
- "Modifica el semestre de la materia Historia a Cuarto"
- "Cambia el profesor asignado de la materia Física a Roberto Castillo"

**Campos actualizables:**
- nombre_materia
- descripción
- créditos
- semestre
- profesor_asignado

**Formato:**
- "Modifica/Cambia/Actualiza [campo] de la materia [Nombre Materia] a/por [nuevo valor]"

---

## 🎯 8. CONSULTAS ESPECIALES Y AVANZADAS

### Consultas combinadas
- "Estudiantes activos nacidos después de 2008"
- "Materias con más de 3 estudiantes inscritos"
- "Profesores sin materias asignadas"
- "Estudiantes que superan el promedio general"

### Consultas con operadores lógicos
- "Materias con al menos 5 estudiantes"
- "Materias con más de 3 alumnos"
- "Estudiantes nacidos antes de 2009"
- "Estudiantes nacidos en 2008 o después"

---

## ⚠️ NOTAS IMPORTANTES

### Variaciones de lenguaje
El agente acepta variaciones comunes:
- "muéstrame" / "muestrame" / "mostrar" / "lista" / "listar" / "ver"
- "cuántos" / "cuantos"
- "materias" / "asignaturas"
- "profesores" / "maestros" / "docentes"
- "estudiantes" / "alumnos"
- "reprobados" / "reprobó" / "reprobaron"
- "modifica" / "cambia" / "actualiza"
- "agrega" / "inserta" / "registra"

### Reconocimiento de nombres
El agente puede reconocer nombres de:
- Estudiantes (por nombre, apellido o ambos)
- Profesores (por nombre, apellido o ambos)
- Materias (acepta variaciones como "matemáticas", "mate", "matemática", etc.)

### Variaciones de materias reconocidas
- **Matemáticas**: "matemáticas", "matematica", "mate", "math", "álgebra", "algebra"
- **Lenguaje**: "lenguaje", "lengua", "literatura", "español", "espanol", "castellano"
- **Ciencias**: "ciencias", "ciencias naturales", "biologia", "biología", "quimica", "química"
- **Historia**: "historia", "historia universal", "sociales"
- **Educación Física**: "educacion fisica", "educación física", "deporte", "deportes", "fisica", "física"
- **Arte**: "arte", "artes", "musica", "música", "dibujo"
- **Inglés**: "ingles", "inglés", "english"
- **Informática**: "informatica", "informática", "computacion", "computación", "programacion", "programación"

### Formatos de fecha
- Fechas deben estar en formato: **YYYY-MM-DD**
- Ejemplos: 2008-05-15, 2020-01-15, 2009-03-20

### Limitaciones
- El agente **NO** puede ejecutar comandos peligrosos (DROP, DELETE, TRUNCATE, etc.)
- Solo permite consultas SELECT para consultas generales
- Las inserciones y actualizaciones están limitadas a los campos específicos mencionados
- Los nombres de estudiantes, profesores y materias deben existir en la base de datos para consultas específicas

---

## 📌 EJEMPLOS DE USO COMPLETO

### Ejemplo 1: Consulta simple
**Usuario:** "Muéstrame todos los estudiantes activos"
**Agente:** Lista todos los estudiantes con estado "Activo"

### Ejemplo 2: Consulta con filtro
**Usuario:** "¿Cuántos estudiantes hay en Matemáticas?"
**Agente:** Devuelve el número total de estudiantes inscritos en Matemáticas

### Ejemplo 3: Consulta de promedio
**Usuario:** "Promedio de Juan Pérez"
**Agente:** Calcula y muestra el promedio de calificaciones de Juan Pérez

### Ejemplo 4: Inserción
**Usuario:** "Agrega un estudiante llamado Pedro Sánchez, email: pedro@email.com, teléfono: 1234567890, fecha de nacimiento: 2008-06-20"
**Agente:** Inserta el nuevo estudiante y confirma con su ID

### Ejemplo 5: Actualización
**Usuario:** "Modifica el email de María García a maria.nueva@email.com"
**Agente:** Actualiza el email y confirma el cambio

### Ejemplo 6: Consulta avanzada
**Usuario:** "Top 5 mejores estudiantes"
**Agente:** Muestra los 5 estudiantes con mejor promedio de calificaciones

---

## 🔄 COMPATIBILIDAD CON AGENTES

Este listado cubre las capacidades de:
- **DemoAgent** (`demo_agent.py`): Agente con patrones predefinidos y soporte completo para INSERT/UPDATE
- **Agent** (`logic_agent.py`): Agente con LLM que puede generar consultas SELECT dinámicas

Algunas funcionalidades (INSERT/UPDATE) solo están disponibles en DemoAgent.

---

*Última actualización: Basado en el código actual del proyecto*

