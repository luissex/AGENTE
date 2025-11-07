"""
Agente de demostración que funciona sin dependencias externas
"""

import db_connector
import re

class DemoAgent:
    def __init__(self):
        # Patrones de consultas comunes
        self.patterns = {
            r'muéstrame todos los estudiantes|muestrame todos los estudiantes|todos los estudiantes|listar estudiantes|ver estudiantes':
                "SELECT * FROM estudiantes ORDER BY id_estudiante ASC",
            r'cuántos estudiantes|cuantos estudiantes|total estudiantes': 
                "SELECT COUNT(*) as total FROM estudiantes",
            r'estudiantes activos|estudiantes que están activos':
                "SELECT * FROM estudiantes WHERE estado = 'Activo' ORDER BY id_estudiante ASC",
            r'profesores|maestros':
                "SELECT * FROM profesores",
            r'materias|asignaturas':
                "SELECT * FROM materias",
            r'mejores calificaciones|mejores notas':
                "SELECT e.nombre, e.apellido, c.nota_final FROM calificaciones c JOIN inscripciones i ON c.id_inscripcion = i.id_inscripcion JOIN estudiantes e ON i.id_estudiante = e.id_estudiante WHERE c.nota_final >= 17 ORDER BY c.nota_final DESC",
            r'estudiantes reprobados|reprobados':
                "SELECT DISTINCT e.nombre, e.apellido FROM calificaciones c JOIN inscripciones i ON c.id_inscripcion = i.id_inscripcion JOIN estudiantes e ON i.id_estudiante = e.id_estudiante WHERE i.estado = 'Reprobado'",
            r'promedio|promedio general':
                "SELECT AVG(nota_final) as promedio_general FROM calificaciones"
        }
        
        # Patrones especiales que requieren procesamiento adicional
        self.special_patterns = [
            r'reprobaron|reprobados|reprobó|reprobó en|reprobados en|que reprobaron|quienes reprobaron|reprobar|reprobadas|reprobada',
            r'promedio de|promedio general de|promedio del estudiante|promedio de las calificaciones de|calificaciones de|notas de',
            r'materias con|materias que tienen|que materias tienen|cuantas materias tienen|cuántas materias tienen|materias con al menos|materias con mas de|materias con más de',
            r'profesores sin|profesores que no tienen|que profesores no tienen|profesores sin materias|profesores sin clases|profesores sin asignacion|profesores sin asignación',
            r'estudiantes que superan|estudiantes que superan el promedio|quienes superan|quienes tienen mejor promedio|mejor promedio que|superan el promedio general|superan el promedio del colegio|promedio del colegio|promedio general',
            r'(top\s*\d+)|(\d+\s*mejores)|(\d+\s*peores)|mejores estudiantes|peores estudiantes|mejores de calificaciones|peores de calificaciones|mejores|peores|mejor promedio|peor promedio|mejores promedios|peores promedios',
            r'(estudiantes|alumnos).*(nacid|nacieron)|nacidos en|nacidos despues|nacidos después|nacidos antes|a partir de|desde\s*\d{4}',
            r'(que\s*materias\s*da\b|materias\s*de\b)',
            r'(mu[eé]strame|muestrame|mostrar|lista|listar|ver)\s+(estudiantes|alumnos|profesores|maestros|materias|asignaturas).*(\bde\b|\bdel\b)',
            r'\b(modifica|cambia|actualiza)\b.*\b(nombre|apellido|fecha\s*de\s*nacimiento|fecha_nacimiento|email|correo|tel[eé]fono|telefono|direcci[oó]n|direccion|estado|fecha\s*de\s*inscripcion|fecha_inscripcion)\b',
            r'\b(agrega|inserta|registr[aá])\b.*\b(estudiante|alumno)\b',
            r'\b(agrega|inserta|registr[aá])\b.*\b(profesor|docente|maestro)\b',
            r'\b(agrega|inserta|registr[aá])\b.*\b(materia|asignatura)\b',
            r'cu[aá]ntos?\s+estudiantes?\s+(est[aá]n\s+)?(asignados?\s+a|inscritos?\s+en|hay\s+en|en)\s+'
        ]
        
        # Obtener lista de materias disponibles para matching
        self.materias_disponibles = self.get_materias_disponibles()
        # Obtener lista de estudiantes disponibles para matching
        self.estudiantes_disponibles = self.get_estudiantes_disponibles()
        # Obtener lista de profesores disponibles para matching
        self.profesores_disponibles = self.get_profesores_disponibles()

    def get_materias_disponibles(self):
        """Obtener lista de materias disponibles en la base de datos"""
        try:
            result = db_connector.execute_query("SELECT nombre_materia FROM materias")
            if result:
                return [materia['nombre_materia'] for materia in result]
            return []
        except:
            return []

    def get_estudiantes_disponibles(self):
        """Obtener lista de estudiantes disponibles en la base de datos"""
        try:
            result = db_connector.execute_query("SELECT nombre, apellido FROM estudiantes")
            if result:
                return [(estudiante['nombre'], estudiante['apellido']) for estudiante in result]
            return []
        except:
            return []

    def get_profesores_disponibles(self):
        """Obtener lista de profesores disponibles en la base de datos"""
        try:
            result = db_connector.execute_query("SELECT nombre, apellido FROM profesores")
            if result:
                return [(profesor['nombre'], profesor['apellido']) for profesor in result]
            return []
        except:
            return []

    def detectar_materia_en_consulta(self, user_input):
        """Detectar qué materia se menciona en la consulta"""
        user_input_lower = user_input.lower()
        
        # Mapeo de variaciones comunes a materias exactas
        variaciones_materias = {
            'matematicas': 'Matemáticas I',
            'matemáticas': 'Matemáticas I', 
            'matematica': 'Matemáticas I',
            'matemática': 'Matemáticas I',
            'mate': 'Matemáticas I',
            'math': 'Matemáticas I',
            'algebra': 'Matemáticas I',
            'álgebra': 'Matemáticas I',
            
            'lenguaje': 'Lenguaje y Literatura',
            'lengua': 'Lenguaje y Literatura',
            'literatura': 'Lenguaje y Literatura',
            'español': 'Lenguaje y Literatura',
            'espanol': 'Lenguaje y Literatura',
            'castellano': 'Lenguaje y Literatura',
            
            'ciencias': 'Ciencias Naturales',
            'ciencias naturales': 'Ciencias Naturales',
            'biologia': 'Ciencias Naturales',
            'biología': 'Ciencias Naturales',
            'quimica': 'Ciencias Naturales',
            'química': 'Ciencias Naturales',
            
            'historia': 'Historia Universal',
            'historia universal': 'Historia Universal',
            'sociales': 'Historia Universal',
            
            'educacion fisica': 'Educación Física I',
            'educación física': 'Educación Física I',
            'educacion fisica': 'Educación Física I',
            'deporte': 'Educación Física I',
            'deportes': 'Educación Física I',
            'fisica': 'Educación Física I',
            'física': 'Educación Física I',
            
            'arte': 'Arte Contemporáneo',
            'artes': 'Arte Contemporáneo',
            'musica': 'Arte Contemporáneo',
            'música': 'Arte Contemporáneo',
            'dibujo': 'Arte Contemporáneo',
            
            'ingles': 'Inglés',
            'inglés': 'Inglés',
            'english': 'Inglés',
            
            'informatica': 'Informática',
            'informática': 'Informática',
            'computacion': 'Informática',
            'computación': 'Informática',
            'programacion': 'Informática',
            'programación': 'Informática'
        }
        
        # Primero buscar variaciones comunes
        for variacion, materia_exacta in variaciones_materias.items():
            if variacion in user_input_lower:
                return materia_exacta
        
        # Buscar coincidencias exactas
        for materia in self.materias_disponibles:
            if materia.lower() in user_input_lower:
                return materia
        
        # Buscar coincidencias parciales más inteligentes
        for materia in self.materias_disponibles:
            palabras_materia = materia.lower().split()
            coincidencias = 0
            for palabra in palabras_materia:
                if palabra in user_input_lower and len(palabra) > 2:  # Evitar palabras muy cortas
                    coincidencias += 1
            
            # Si al menos la mitad de las palabras coinciden, es probable que sea esa materia
            if coincidencias >= len(palabras_materia) // 2:
                return materia
        
        return None

    def normalizar_texto(self, texto):
        """Normalizar texto removiendo tildes y convirtiendo a minúsculas"""
        import unicodedata
        # Remover tildes y caracteres especiales
        texto_normalizado = unicodedata.normalize('NFD', texto.lower())
        texto_sin_tildes = ''.join(c for c in texto_normalizado if unicodedata.category(c) != 'Mn')
        return texto_sin_tildes

    def detectar_estudiante_en_consulta(self, user_input):
        """Detectar qué estudiante se menciona en la consulta"""
        user_input_normalizado = self.normalizar_texto(user_input)
        
        # Buscar coincidencias normalizadas de nombre y apellido
        for nombre, apellido in self.estudiantes_disponibles:
            nombre_normalizado = self.normalizar_texto(nombre)
            apellido_normalizado = self.normalizar_texto(apellido)
            
            # Buscar "nombre apellido" o "apellido, nombre"
            if f"{nombre_normalizado} {apellido_normalizado}" in user_input_normalizado:
                return (nombre, apellido)
            if f"{apellido_normalizado} {nombre_normalizado}" in user_input_normalizado:
                return (nombre, apellido)
            if f"{apellido_normalizado}, {nombre_normalizado}" in user_input_normalizado:
                return (nombre, apellido)
        
        # Buscar solo por nombre (si es único)
        nombres_unicos = {}
        for nombre, apellido in self.estudiantes_disponibles:
            nombre_normalizado = self.normalizar_texto(nombre)
            if nombre_normalizado not in nombres_unicos:
                nombres_unicos[nombre_normalizado] = (nombre, apellido)
            else:
                # Si hay duplicados, marcar como no único
                nombres_unicos[nombre_normalizado] = None
        
        for nombre, apellido in self.estudiantes_disponibles:
            nombre_normalizado = self.normalizar_texto(nombre)
            if nombres_unicos.get(nombre_normalizado) and nombre_normalizado in user_input_normalizado:
                return (nombre, apellido)
        
        # Buscar solo por apellido (si es único)
        apellidos_unicos = {}
        for nombre, apellido in self.estudiantes_disponibles:
            apellido_normalizado = self.normalizar_texto(apellido)
            if apellido_normalizado not in apellidos_unicos:
                apellidos_unicos[apellido_normalizado] = (nombre, apellido)
            else:
                # Si hay duplicados, marcar como no único
                apellidos_unicos[apellido_normalizado] = None
        
        for nombre, apellido in self.estudiantes_disponibles:
            apellido_normalizado = self.normalizar_texto(apellido)
            if apellidos_unicos.get(apellido_normalizado) and apellido_normalizado in user_input_normalizado:
                return (nombre, apellido)
        
        return None

    def detectar_profesor_en_consulta(self, user_input):
        """Detectar qué profesor se menciona en la consulta"""
        user_input_normalizado = self.normalizar_texto(user_input)
        
        # Buscar coincidencias normalizadas de nombre y apellido
        for nombre, apellido in self.profesores_disponibles:
            nombre_normalizado = self.normalizar_texto(nombre)
            apellido_normalizado = self.normalizar_texto(apellido)
            
            # Buscar "nombre apellido" o "apellido, nombre"
            if f"{nombre_normalizado} {apellido_normalizado}" in user_input_normalizado:
                return (nombre, apellido)
            if f"{apellido_normalizado} {nombre_normalizado}" in user_input_normalizado:
                return (nombre, apellido)
            if f"{apellido_normalizado}, {nombre_normalizado}" in user_input_normalizado:
                return (nombre, apellido)
        
        # Buscar solo por nombre (si es único)
        nombres_unicos = {}
        for nombre, apellido in self.profesores_disponibles:
            nombre_normalizado = self.normalizar_texto(nombre)
            if nombre_normalizado not in nombres_unicos:
                nombres_unicos[nombre_normalizado] = (nombre, apellido)
            else:
                # Si hay duplicados, marcar como no único
                nombres_unicos[nombre_normalizado] = None
        
        for nombre, apellido in self.profesores_disponibles:
            nombre_normalizado = self.normalizar_texto(nombre)
            if nombres_unicos.get(nombre_normalizado) and nombre_normalizado in user_input_normalizado:
                return (nombre, apellido)
        
        # Buscar solo por apellido (si es único)
        apellidos_unicos = {}
        for nombre, apellido in self.profesores_disponibles:
            apellido_normalizado = self.normalizar_texto(apellido)
            if apellido_normalizado not in apellidos_unicos:
                apellidos_unicos[apellido_normalizado] = (nombre, apellido)
            else:
                # Si hay duplicados, marcar como no único
                apellidos_unicos[apellido_normalizado] = None
        
        for nombre, apellido in self.profesores_disponibles:
            apellido_normalizado = self.normalizar_texto(apellido)
            if apellidos_unicos.get(apellido_normalizado) and apellido_normalizado in user_input_normalizado:
                return (nombre, apellido)
        
        return None

    def detectar_cantidad_y_operador(self, user_input):
        """Detecta cantidad (número) y operador (">" o ">=") según la frase.
        Devuelve (numero:int|None, operador:str|None)."""
        import re
        texto = self.normalizar_texto(user_input)

        # Mapa de números en texto a enteros
        palabras_a_num = {
            'uno': 1, 'una': 1, 'un': 1,
            'dos': 2,
            'tres': 3,
            'cuatro': 4,
            'cinco': 5,
            'seis': 6,
            'siete': 7,
            'ocho': 8,
            'nueve': 9,
            'diez': 10
        }

        # Detectar operador por expresiones comunes
        operador = None
        if re.search(r'\bmas de\b|\bmás de\b', texto):
            operador = '>'
        if re.search(r'\bal menos\b|\bpor lo menos\b|\bminimo\b|\bmínimo\b|\b\d+\s*o\s*mas\b|\b\d+\s*o\s*más\b', texto):
            operador = '>='  # "al menos" implica >=

        # Buscar dígitos
        m = re.search(r'\b(\d+)\b', texto)
        if m:
            numero = int(m.group(1))
            # Si no especificó operador, por defecto usar '>='
            return numero, (operador or '>=')

        # Buscar palabras numéricas
        for palabra, val in palabras_a_num.items():
            if re.search(rf'\b{palabra}\b', texto):
                return val, (operador or '>=')

        return None, None

    def generar_consulta_materias_con_estudiantes(self, numero_minimo, operador):
        """Generar consulta SQL para materias con filtro COUNT usando operador dado (">" o ">=")."""
        op = '>' if operador == '>' else '>='
        return f"""
        SELECT m.nombre_materia, COUNT(i.id_estudiante) as total_inscritos
        FROM materias m
        LEFT JOIN inscripciones i ON m.id_materia = i.id_materia
        GROUP BY m.id_materia, m.nombre_materia
        HAVING COUNT(i.id_estudiante) {op} {int(numero_minimo)}
        ORDER BY total_inscritos DESC
        """

    def generar_consulta_profesores_sin_materias(self):
        """Generar consulta SQL para profesores sin materias asignadas"""
        return """
        SELECT p.nombre, p.apellido
        FROM profesores p
        LEFT JOIN materias m ON p.id_profesor = m.profesor_asignado
        WHERE m.profesor_asignado IS NULL
        ORDER BY p.apellido, p.nombre
        """

    def generar_consulta_estudiantes_superan_promedio(self):
        """Generar consulta SQL para estudiantes que superan el promedio general"""
        return """
        SELECT e.nombre, e.apellido, ROUND(AVG(c.nota_final), 2) as promedio_personal
        FROM estudiantes e
        JOIN inscripciones i ON e.id_estudiante = i.id_estudiante
        JOIN calificaciones c ON i.id_inscripcion = c.id_inscripcion
        WHERE c.nota_final IS NOT NULL
        GROUP BY e.id_estudiante, e.nombre, e.apellido
        HAVING AVG(c.nota_final) > (
            SELECT AVG(nota_final) 
            FROM calificaciones 
            WHERE nota_final IS NOT NULL
        )
        ORDER BY promedio_personal DESC
        """

    def detectar_top_mejores_peores(self, user_input):
        """Detectar N (top) y si pide mejores (DESC) o peores (ASC). Devuelve (n, orden)."""
        import re
        texto = self.normalizar_texto(user_input)
        # Número
        n = None
        m = re.search(r'top\s*(\d+)', texto)
        if m:
            n = int(m.group(1))
        if n is None:
            m = re.search(r'\b(\d+)\s*(mejores|peores)\b', texto)
            if m:
                n = int(m.group(1))
        # Default si no indicó
        if n is None:
            m = re.search(r'\btop\b', texto)
            if m:
                n = 3
        if n is None:
            n = 3

        # Orden
        orden = 'DESC'
        if re.search(r'peor|peores', texto):
            orden = 'ASC'
        else:
            # si menciona mejores -> DESC (ya default)
            pass

        return n, orden

    def generar_consulta_top_estudiantes(self, n, orden):
        """Generar SQL de top N mejores/peores por promedio."""
        order_sql = 'DESC' if orden.upper() == 'DESC' else 'ASC'
        return f"""
        SELECT e.nombre, e.apellido, ROUND(AVG(c.nota_final), 2) AS promedio
        FROM estudiantes e
        JOIN inscripciones i ON e.id_estudiante = i.id_estudiante
        JOIN calificaciones c ON i.id_inscripcion = c.id_inscripcion
        WHERE c.nota_final IS NOT NULL
        GROUP BY e.id_estudiante, e.nombre, e.apellido
        ORDER BY AVG(c.nota_final) {order_sql}
        LIMIT {int(n)}
        """

    def generar_consulta_promedio_estudiante(self, nombre, apellido):
        """Generar consulta SQL para calcular el promedio de un estudiante específico"""
        return f"""
        SELECT ROUND(AVG(c.nota_final), 2) as promedio_estudiante
        FROM calificaciones c
        JOIN inscripciones i ON c.id_inscripcion = i.id_inscripcion
        JOIN estudiantes e ON i.id_estudiante = e.id_estudiante
        WHERE e.nombre = '{nombre}' AND e.apellido = '{apellido}'
        AND c.nota_final IS NOT NULL
        """

    def generar_consulta_reprobados_materia(self, materia):
        """Generar consulta SQL para estudiantes que reprobaron una materia específica"""
        return f"""
        SELECT DISTINCT e.nombre, e.apellido, m.nombre_materia
        FROM estudiantes e
        JOIN inscripciones i ON e.id_estudiante = i.id_estudiante
        JOIN materias m ON i.id_materia = m.id_materia
        WHERE i.estado = 'Reprobado' 
        AND m.nombre_materia = '{materia}'
        ORDER BY e.id_estudiante ASC
        """

    def generar_consulta_materias_de_profesor(self, nombre, apellido):
        """Generar SQL de materias dictadas por un profesor específico."""
        return f"""
        SELECT m.nombre_materia
        FROM materias m
        JOIN profesores p ON p.id_profesor = m.profesor_asignado
        WHERE p.nombre = '{nombre}' AND p.apellido = '{apellido}'
        ORDER BY m.nombre_materia
        """
    
    def generar_consulta_contar_estudiantes_materia(self, materia):
        """Generar consulta SQL para obtener estudiantes asignados a una materia específica"""
        return f"""
        SELECT DISTINCT e.id_estudiante, e.nombre, e.apellido, m.nombre_materia
        FROM materias m
        JOIN inscripciones i ON m.id_materia = i.id_materia
        JOIN estudiantes e ON i.id_estudiante = e.id_estudiante
        WHERE m.nombre_materia = '{materia}'
        ORDER BY e.id_estudiante ASC
        """

    def detectar_consulta_generica(self, user_input):
        """Detecta entidad objetivo (estudiantes/profesores/materias) y valor de filtro libre tras 'de'/'del'.
        Devuelve (entidad:str, filtro:str) o (None,None)."""
        txt = self.normalizar_texto(user_input)
        import re
        entidad = None
        if re.search(r'\b(estudiantes|alumnos)\b', txt):
            entidad = 'estudiantes'
        elif re.search(r'\b(profesores|maestros)\b', txt):
            entidad = 'profesores'
        elif re.search(r'\b(materias|asignaturas)\b', txt):
            entidad = 'materias'
        if not entidad:
            return None, None

        # Capturar texto después de la última ' de ' o ' del '
        m = re.search(r'\bdel\b\s+(.+)$', txt)
        if not m:
            m = re.search(r'\bde\b\s+(.+)$', txt)
        if not m:
            return entidad, None
        filtro = m.group(1).strip()
        return entidad, filtro

    def generar_sql_consulta_generica(self, entidad, filtro):
        """Construye SELECT + WHERE dinámico según entidad y filtro libre.
        Estudiantes: busca en direccion y estado si menciona 'activo'.
        Profesores: busca en especialidad.
        Materias: detecta 'semestre' o busca por nombre_materia."""
        filtro = (filtro or '').strip()
        if entidad == 'estudiantes':
            where_parts = []
            if filtro:
                # si menciona 'activo' no lo consideramos parte de LIKE
                if 'activo' in self.normalizar_texto(filtro):
                    where_parts.append("estado = 'Activo'")
                    # quitar palabra activo del filtro restante
                    filtro = self.normalizar_texto(filtro).replace('activo', '').strip()
                if filtro:
                    where_parts.append(f"direccion LIKE '%{filtro}%' ")
            where_clause = ' AND '.join(p for p in where_parts if p) or '1=1'
            return f"""
            SELECT nombre, apellido, direccion, estado
            FROM estudiantes
            WHERE {where_clause}
            ORDER BY id_estudiante ASC
            """
        elif entidad == 'profesores':
            like = f"especialidad LIKE '%{filtro}%'" if filtro else '1=1'
            return f"""
            SELECT nombre, apellido, especialidad
            FROM profesores
            WHERE {like}
            ORDER BY apellido, nombre
            """
        elif entidad == 'materias':
            nf = self.normalizar_texto(filtro)
            if 'semestre' in nf or 'semestre' in nf:
                like = f"semestre LIKE '%{filtro}%'" if filtro else '1=1'
                return f"""
                SELECT nombre_materia, semestre, creditos
                FROM materias
                WHERE {like}
                ORDER BY semestre, nombre_materia
                """
            like = f"nombre_materia LIKE '%{filtro}%'" if filtro else '1=1'
            return f"""
            SELECT nombre_materia, descripcion, creditos, semestre
            FROM materias
            WHERE {like}
            ORDER BY nombre_materia
            """
        else:
            return None

    def parsear_insercion_estudiante(self, user_input):
        """Parsea inserción de estudiante desde lenguaje natural.
        Devuelve dict con campos o None si no aplica."""
        import re
        txt = self.normalizar_texto(user_input)
        if not re.search(r'\b(agrega|inserta|registr[aá])\b', txt):
            return None
        if not re.search(r'\b(estudiante|alumno)\b', txt):
            return None

        data = {
            'nombre': None,
            'apellido': None,
            'email': None,
            'telefono': None,
            'direccion': None,
            'estado': 'Activo',
            'fecha_nacimiento': None,
        }
        # nombre o llamado
        m = re.search(r'(?:nombre\s+|llamad[oa]\s+)([^,]+)', user_input, flags=re.IGNORECASE)
        if not m:
            # fallback: después de 'estudiante/alumno' hasta coma
            m = re.search(r'(?:estudiante|alumno)\s+(?:de\s+)?(?:nombre\s+)?([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            full = m.group(1).strip()
            partes = full.split()
            if partes:
                data['nombre'] = partes[0]
                data['apellido'] = ' '.join(partes[1:]) if len(partes) > 1 else ''

        # email/correo
        m = re.search(r'(?:correo\s*electr[oó]nico|email)\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['email'] = m.group(1).strip()
        # telefono
        m = re.search(r'(?:n[uú]mero\s*de\s*tel[eé]fono|tel[eé]fono|telefono)\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['telefono'] = m.group(1).strip()
        # direccion
        m = re.search(r'(?:direcci[oó]n|direccion)\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['direccion'] = m.group(1).strip()
        # estado
        m = re.search(r'\bestado\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['estado'] = m.group(1).strip()
        # fecha nacimiento
        m = re.search(r'(?:fecha\s*de\s*nacimiento|fecha_nacimiento)\s*:\s*(\d{4}-\d{2}-\d{2})', user_input, flags=re.IGNORECASE)
        if not m:
            # variante sin dos puntos
            m = re.search(r'(?:fecha\s*de\s*nacimiento|fecha_nacimiento)\s*(\d{4}-\d{2}-\d{2})', user_input, flags=re.IGNORECASE)
        if m:
            data['fecha_nacimiento'] = m.group(1)

        # validaciones básicas
        if not data['nombre']:
            return None
        if data['email'] and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', data['email']):
            return None
        if data['fecha_nacimiento'] and not re.match(r'^\d{4}-\d{2}-\d{2}$', data['fecha_nacimiento']):
            return None
        return data

    def ejecutar_insert_estudiante(self, data):
        """Inserta estudiante con parámetros y devuelve mensaje con ID."""
        # Unicidad por email si se proporciona
        if data.get('email'):
            ex = db_connector.execute_query(
                "SELECT id_estudiante FROM estudiantes WHERE email = %s",
                (data['email'],)
            )
            if ex:
                return False, "Error: email ya registrado."

        ins = (
            "INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento, email, telefono, direccion, estado) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s)"
        )
        params = (
            data.get('nombre'),
            data.get('apellido') or '',
            data.get('fecha_nacimiento'),
            data.get('email'),
            data.get('telefono'),
            data.get('direccion'),
            data.get('estado') or 'Activo',
        )
        res = db_connector.execute_query(ins, params)
        if res is None:
            return False, "Error al insertar el estudiante."
        # Recuperar ID (por email si hay, sino por nombre/apellido/fecha)
        if data.get('email'):
            sel = db_connector.execute_query("SELECT id_estudiante FROM estudiantes WHERE email = %s", (data['email'],))
        else:
            sel = db_connector.execute_query(
                "SELECT id_estudiante FROM estudiantes WHERE nombre=%s AND apellido=%s ORDER BY id_estudiante DESC LIMIT 1",
                (data.get('nombre'), data.get('apellido') or '')
            )
        if sel:
            return True, f"Estudiante agregado: ID {sel[0]['id_estudiante']}"
        return True, "Estudiante agregado."

    def parsear_insercion_profesor(self, user_input):
        """Parsea inserción de profesor/docente/maestro desde lenguaje natural.
        Devuelve dict o None."""
        import re
        txt = self.normalizar_texto(user_input)
        if not re.search(r'\b(agrega|inserta|registr[aá])\b', txt):
            return None
        if not re.search(r'\b(profesor|docente|maestro)\b', txt):
            return None

        data = {
            'nombre': None,
            'apellido': None,
            'especialidad': None,
            'email': None,
            'telefono': None,
            'estado': 'Activo',
            'fecha_contratacion': None,
        }
        # nombre o llamado
        m = re.search(r'(?:nombre\s+|llamad[oa]\s+)([^,]+)', user_input, flags=re.IGNORECASE)
        if not m:
            m = re.search(r'(?:profesor|docente|maestro)\s+(?:de\s+)?(?:nombre\s+)?([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            full = m.group(1).strip()
            partes = full.split()
            if partes:
                data['nombre'] = partes[0]
                data['apellido'] = ' '.join(partes[1:]) if len(partes) > 1 else ''

        # especialidad
        m = re.search(r'especialidad\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['especialidad'] = m.group(1).strip()
        # email/correo
        m = re.search(r'(?:correo\s*electr[oó]nico|email)\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['email'] = m.group(1).strip()
        # telefono
        m = re.search(r'(?:tel[eé]fono|telefono)\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['telefono'] = m.group(1).strip()
        # estado
        m = re.search(r'\bestado\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['estado'] = m.group(1).strip()
        # fecha_contratacion
        m = re.search(r'(?:fecha\s*de\s*contrataci[oó]n|fecha_contratacion)\s*:\s*(\d{4}-\d{2}-\d{2})', user_input, flags=re.IGNORECASE)
        if not m:
            m = re.search(r'(?:fecha\s*de\s*contrataci[oó]n|fecha_contratacion)\s*(\d{4}-\d{2}-\d{2})', user_input, flags=re.IGNORECASE)
        if m:
            data['fecha_contratacion'] = m.group(1)

        # validaciones básicas
        if not data['nombre']:
            return None
        if data['email'] and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', data['email']):
            return None
        if data['fecha_contratacion'] and not re.match(r'^\d{4}-\d{2}-\d{2}$', data['fecha_contratacion']):
            return None
        return data

    def ejecutar_insert_profesor(self, data):
        """Inserta profesor; email único. Devuelve mensaje con ID."""
        if data.get('email'):
            ex = db_connector.execute_query(
                "SELECT id_profesor FROM profesores WHERE email = %s",
                (data['email'],)
            )
            if ex:
                return False, "Error: email de profesor ya registrado."
        ins = (
            "INSERT INTO profesores (nombre, apellido, especialidad, email, telefono, fecha_contratacion, estado) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s)"
        )
        params = (
            data.get('nombre'),
            data.get('apellido') or '',
            data.get('especialidad'),
            data.get('email'),
            data.get('telefono'),
            data.get('fecha_contratacion'),
            data.get('estado') or 'Activo',
        )
        res = db_connector.execute_query(ins, params)
        if res is None:
            return False, "Error al insertar el profesor."
        # recuperar id
        if data.get('email'):
            sel = db_connector.execute_query("SELECT id_profesor FROM profesores WHERE email = %s", (data['email'],))
        else:
            sel = db_connector.execute_query(
                "SELECT id_profesor FROM profesores WHERE nombre=%s AND apellido=%s ORDER BY id_profesor DESC LIMIT 1",
                (data.get('nombre'), data.get('apellido') or '')
            )
        if sel:
            return True, f"Profesor agregado: ID {sel[0]['id_profesor']}"
        return True, "Profesor agregado."

    def parsear_insercion_materia(self, user_input):
        """Parsea inserción de materia/asignatura. Devuelve dict o None."""
        import re
        txt = self.normalizar_texto(user_input)
        if not re.search(r'\b(agrega|inserta|registr[aá])\b', txt):
            return None
        if not re.search(r'\b(materia|asignatura)\b', txt):
            return None
        data = {
            'nombre_materia': None,
            'descripcion': None,
            'creditos': None,
            'semestre': None,
            'profesor_asignado': None,
        }
        # nombre por 'llamada'
        m = re.search(r'(?:llamada|llamado)\s+([^,]+)', user_input, flags=re.IGNORECASE)
        if not m:
            # después de 'materia/asignatura' hasta coma o 'descripción:'
            m = re.search(r'(?:materia|asignatura)\s*[:]?\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['nombre_materia'] = m.group(1).strip()
        # descripcion
        m = re.search(r'descripci[oó]n\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['descripcion'] = m.group(1).strip()
        # creditos
        m = re.search(r'cr[eé]ditos?\s*:\s*(\d+)', user_input, flags=re.IGNORECASE)
        if m:
            data['creditos'] = int(m.group(1))
        # semestre
        m = re.search(r'semestre\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['semestre'] = m.group(1).strip()
        # profesor asignado
        m = re.search(r'(?:profesor\s*asignado|profesor)\s*:\s*([^,]+)', user_input, flags=re.IGNORECASE)
        if m:
            data['profesor_asignado'] = m.group(1).strip()

        if not data['nombre_materia']:
            return None
        return data

    def ejecutar_insert_materia(self, data):
        """Inserta materia; resuelve profesor_asignado por nombre si se provee."""
        prof_id = None
        if data.get('profesor_asignado'):
            prof_id = self.obtener_id_profesor_por_nombre(data['profesor_asignado'])
            if not prof_id:
                return False, f"No se encontró el profesor '{data['profesor_asignado']}'."
        ins = (
            "INSERT INTO materias (nombre_materia, descripcion, creditos, semestre, profesor_asignado) "
            "VALUES (%s, %s, %s, %s, %s)"
        )
        params = (
            data.get('nombre_materia'),
            data.get('descripcion'),
            data.get('creditos'),
            data.get('semestre'),
            prof_id,
        )
        res = db_connector.execute_query(ins, params)
        if res is None:
            return False, "Error al insertar la materia."
        # recuperar id
        sel = db_connector.execute_query(
            "SELECT id_materia FROM materias WHERE nombre_materia = %s ORDER BY id_materia DESC LIMIT 1",
            (data.get('nombre_materia'),)
        )
        if sel:
            return True, f"Materia agregada: ID {sel[0]['id_materia']}"
        return True, "Materia agregada."

    def parsear_instruccion_update(self, user_input):
        """Parsea instrucciones del tipo Modifica/Cambia/Actualiza <campo> de/del alumno <Nombre Apellido> a/por <valor>.
        Devuelve (campo_columna, nombre, apellido, nuevo_valor) o (None, None, None, None)."""
        txt = self.normalizar_texto(user_input)
        import re
        # Mapa de campo natural -> columna BD
        campo_map = {
            'nombre': 'nombre',
            'apellido': 'apellido',
            'fecha de nacimiento': 'fecha_nacimiento',
            'fecha_nacimiento': 'fecha_nacimiento',
            'email': 'email', 'correo': 'email',
            'telefono': 'telefono', 'teléfono': 'telefono',
            'direccion': 'direccion', 'dirección': 'direccion',
            'estado': 'estado',
            'fecha de inscripcion': 'fecha_inscripcion',
            'fecha_inscripcion': 'fecha_inscripcion',
        }
        # Detectar campo
        campo_detectado = None
        for natural, columna in campo_map.items():
            if re.search(rf"\b{re.escape(natural)}\b", txt):
                campo_detectado = columna
                break
        if not campo_detectado:
            return None, None, None, None

        # Extraer nuevo valor usando ' a ' o ' por ' desde el texto ORIGINAL (para preservar mayúsculas/acentos)
        nuevo_valor = None
        m_orig = re.search(r'\b(?:a|por)\b\s+(.+)$', user_input, flags=re.IGNORECASE)
        if m_orig:
            nuevo_valor = m_orig.group(1).strip()
        if not nuevo_valor:
            return None, None, None, None

        # Detectar estudiante en la instrucción
        estudiante = self.detectar_estudiante_en_consulta(user_input)
        if not estudiante:
            # Fallback: intentar por un solo token luego de "de"/"del alumno" si es único en BD
            m_tok = re.search(r'\b(?:de|del|de\s+el)\b\s+([A-Za-zÁÉÍÓÚáéíóúñÑ]+)\b', user_input, flags=re.IGNORECASE)
            if m_tok:
                token = m_tok.group(1)
                unico = db_connector.execute_query(
                    """
                    SELECT nombre, apellido
                    FROM estudiantes
                    WHERE nombre LIKE %s OR apellido LIKE %s
                    """,
                    (f"%{token}%", f"%{token}%")
                )
                if unico and len(unico) == 1:
                    estudiante = (unico[0]['nombre'], unico[0]['apellido'])
        if not estudiante:
            return None, None, None, None
        nombre, apellido = estudiante
        return campo_detectado, nombre, apellido, nuevo_valor

    def ejecutar_update_nombre_apellido(self, nombre, apellido, nuevo_nombre, nuevo_apellido):
        """Actualiza simultáneamente nombre y apellido del estudiante indicado."""
        sel = "SELECT COUNT(*) AS cnt FROM estudiantes WHERE nombre=%s AND apellido=%s"
        res = db_connector.execute_query(sel, (nombre, apellido))
        try:
            cnt = res[0]['cnt'] if res else 0
        except Exception:
            cnt = 0
        if cnt == 0:
            return False, f"No se encontró al estudiante {nombre} {apellido}."

        upd = "UPDATE estudiantes SET nombre = %s, apellido = %s WHERE nombre = %s AND apellido = %s"
        upd_res = db_connector.execute_query(upd, (nuevo_nombre, nuevo_apellido, nombre, apellido))
        if upd_res is None:
            return False, "Error al ejecutar la actualización del nombre completo."
        return True, f"Actualizado nombre completo a '{nuevo_nombre} {nuevo_apellido}'."

    def ejecutar_update_estudiante(self, campo, nombre, apellido, nuevo_valor):
        """Verifica existencia y ejecuta UPDATE parametrizado en estudiantes."""
        # Verificar existencia
        sel = "SELECT COUNT(*) AS cnt FROM estudiantes WHERE nombre=%s AND apellido=%s"
        res = db_connector.execute_query(sel, (nombre, apellido))
        try:
            cnt = res[0]['cnt'] if res else 0
        except Exception:
            cnt = 0
        if cnt == 0:
            return False, f"No se encontró al estudiante {nombre} {apellido}."

        # Campos permitidos (seguridad)
        permitidos = {'nombre','apellido','fecha_nacimiento','email','telefono','direccion','estado','fecha_inscripcion'}
        if campo not in permitidos:
            return False, "Campo no permitido para actualización."

        upd = f"UPDATE estudiantes SET {campo} = %s WHERE nombre = %s AND apellido = %s"
        upd_res = db_connector.execute_query(upd, (nuevo_valor, nombre, apellido))
        if upd_res is None:
            return False, "Error al ejecutar la actualización."
        return True, f"Actualizado {campo} de {nombre} {apellido} a '{nuevo_valor}'."

    def parsear_instruccion_update_profesor(self, user_input):
        """Parsea instrucciones de actualización para profesores.
        Devuelve (campo_columna, nombre, apellido, nuevo_valor) o (None,...)."""
        import re
        txt_norm = self.normalizar_texto(user_input)
        # Debe mencionar 'profesor'
        if 'profesor' not in txt_norm:
            return None, None, None, None
        campo_map = {
            'nombre': 'nombre',
            'apellido': 'apellido',
            'especialidad': 'especialidad',
            'email': 'email', 'correo': 'email',
            'telefono': 'telefono', 'teléfono': 'telefono',
            'fecha de contratacion': 'fecha_contratacion',
            'fecha_contratacion': 'fecha_contratacion',
            'estado': 'estado',
        }
        campo_detectado = None
        for natural, columna in campo_map.items():
            if re.search(rf"\b{re.escape(natural)}\b", txt_norm):
                campo_detectado = columna
                break
        if not campo_detectado:
            return None, None, None, None

        # Extraer nuevo valor tras ' a ' o ' por ' (preservando original)
        m_val = re.search(r'\b(?:a|por)\b\s+(.+)$', user_input, flags=re.IGNORECASE)
        if not m_val:
            return None, None, None, None
        nuevo_valor = m_val.group(1).strip()

        profesor = self.detectar_profesor_en_consulta(user_input)
        if not profesor:
            # Fallback: intentar token después de 'profesor'
            m_tok = re.search(r'profesor\s+([A-Za-zÁÉÍÓÚáéíóúñÑ]+)', user_input, flags=re.IGNORECASE)
            if m_tok:
                token = m_tok.group(1)
                unico = db_connector.execute_query(
                    """
                    SELECT nombre, apellido
                    FROM profesores
                    WHERE nombre LIKE %s OR apellido LIKE %s
                    """,
                    (f"%{token}%", f"%{token}%")
                )
                if unico and len(unico) == 1:
                    profesor = (unico[0]['nombre'], unico[0]['apellido'])
        if not profesor:
            return None, None, None, None
        n, a = profesor
        return campo_detectado, n, a, nuevo_valor

    def ejecutar_update_profesor(self, campo, nombre, apellido, nuevo_valor):
        """Verifica existencia y ejecuta UPDATE parametrizado en profesores."""
        sel = "SELECT COUNT(*) AS cnt FROM profesores WHERE nombre=%s AND apellido=%s"
        res = db_connector.execute_query(sel, (nombre, apellido))
        try:
            cnt = res[0]['cnt'] if res else 0
        except Exception:
            cnt = 0
        if cnt == 0:
            return False, f"No se encontró al profesor {nombre} {apellido}."

        permitidos = {'nombre','apellido','especialidad','email','telefono','fecha_contratacion','estado'}
        if campo not in permitidos:
            return False, "Campo no permitido para actualización."

        upd = f"UPDATE profesores SET {campo} = %s WHERE nombre = %s AND apellido = %s"
        upd_res = db_connector.execute_query(upd, (nuevo_valor, nombre, apellido))
        if upd_res is None:
            return False, "Error al ejecutar la actualización."
        return True, "Profesor actualizado exitosamente."

    def ejecutar_update_profesor_nombre_apellido(self, nombre, apellido, nuevo_nombre, nuevo_apellido):
        sel = "SELECT COUNT(*) AS cnt FROM profesores WHERE nombre=%s AND apellido=%s"
        res = db_connector.execute_query(sel, (nombre, apellido))
        try:
            cnt = res[0]['cnt'] if res else 0
        except Exception:
            cnt = 0
        if cnt == 0:
            return False, f"No se encontró al profesor {nombre} {apellido}."
        upd = "UPDATE profesores SET nombre = %s, apellido = %s WHERE nombre = %s AND apellido = %s"
        upd_res = db_connector.execute_query(upd, (nuevo_nombre, nuevo_apellido, nombre, apellido))
        if upd_res is None:
            return False, "Error al ejecutar la actualización del nombre del profesor."
        return True, "Profesor actualizado exitosamente."

    def parsear_instruccion_update_materia(self, user_input):
        """Parsea instrucciones para actualizar materias.
        Devuelve (campo_columna, nombre_materia_actual, nuevo_valor) o (None,...)."""
        import re
        txt_norm = self.normalizar_texto(user_input)
        if 'materia' not in txt_norm and 'asignatura' not in txt_norm:
            return None, None, None

        campo_map = {
            'nombre': 'nombre_materia', 'nombre de la materia': 'nombre_materia', 'nombre_materia': 'nombre_materia',
            'descripcion': 'descripcion', 'descripción': 'descripcion',
            'creditos': 'creditos', 'créditos': 'creditos',
            'semestre': 'semestre',
            'profesor asignado': 'profesor_asignado', 'profesor_asignado': 'profesor_asignado'
        }
        campo_detectado = None
        for natural, columna in campo_map.items():
            if re.search(rf"\b{re.escape(natural)}\b", txt_norm):
                campo_detectado = columna
                break
        if not campo_detectado:
            return None, None, None

        # Extraer nombre actual de materia: entre 'materia ' y ' a|por '
        m_mat = re.search(r'(?:materia|asignatura)\s+(.+?)\s+(?:a|por)\b', user_input, flags=re.IGNORECASE)
        if not m_mat:
            return None, None, None
        nombre_materia_actual = m_mat.group(1).strip()

        # Extraer nuevo valor (texto posterior a 'a ' o 'por ')
        m_val = re.search(r'\b(?:a|por)\b\s+(.+)$', user_input, flags=re.IGNORECASE)
        if not m_val:
            return None, None, None
        nuevo_valor = m_val.group(1).strip()
        return campo_detectado, nombre_materia_actual, nuevo_valor

    def obtener_id_profesor_por_nombre(self, nombre_completo):
        """Busca id_profesor por nombre completo (nombre y apellido)."""
        partes = nombre_completo.strip().split()
        if not partes:
            return None
        nombre = partes[0]
        apellido = ' '.join(partes[1:]) if len(partes) > 1 else ''
        if not apellido:
            # Intentar por nombre único
            res = db_connector.execute_query(
                "SELECT id_profesor FROM profesores WHERE nombre = %s",
                (nombre,)
            )
            if res and len(res) == 1:
                return res[0]['id_profesor']
            return None
        res = db_connector.execute_query(
            "SELECT id_profesor FROM profesores WHERE nombre = %s AND apellido = %s",
            (nombre, apellido)
        )
        if res and len(res) == 1:
            return res[0]['id_profesor']
        return None

    def ejecutar_update_materia(self, campo, nombre_materia_actual, nuevo_valor):
        """Verifica existencia de materia y actualiza campo. Para profesor_asignado convierte a id."""
        # Buscar materia por nombre exacto, si no, por LIKE
        sel = db_connector.execute_query(
            "SELECT id_materia FROM materias WHERE nombre_materia = %s",
            (nombre_materia_actual,)
        )
        if not sel:
            sel = db_connector.execute_query(
                "SELECT id_materia FROM materias WHERE nombre_materia LIKE %s",
                (f"%{nombre_materia_actual}%",)
            )
        if not sel:
            return False, f"No se encontró la materia '{nombre_materia_actual}'."
        id_materia = sel[0]['id_materia']

        permitidos = {'nombre_materia','descripcion','creditos','semestre','profesor_asignado'}
        if campo not in permitidos:
            return False, "Campo de materia no permitido."

        valor_param = nuevo_valor
        if campo == 'creditos':
            try:
                valor_param = int(nuevo_valor)
            except Exception:
                return False, "Créditos debe ser un número entero."
        if campo == 'profesor_asignado':
            prof_id = self.obtener_id_profesor_por_nombre(nuevo_valor)
            if not prof_id:
                return False, f"No se encontró el profesor '{nuevo_valor}'."
            valor_param = prof_id

        upd = f"UPDATE materias SET {campo} = %s WHERE id_materia = %s"
        upd_res = db_connector.execute_query(upd, (valor_param, id_materia))
        if upd_res is None:
            return False, "Error al actualizar la materia."
        return True, "Materia actualizada exitosamente."

    def detectar_filtro_nacimiento(self, user_input):
        """Detecta filtro de nacimiento: operador sobre YEAR(fecha_nacimiento) y si requiere estado Activo.
        Devuelve (operador:str, anio:int) y flag_activos:bool o (None,None),False si no aplica."""
        import re
        txt = self.normalizar_texto(user_input)
        activos = bool(re.search(r'\bactivo[s]?\b', txt)) or bool(re.search(r'\balumno[s]?\b|\bestudiante[s]?\b', txt))  # se permite, pero solo se filtrará si dice activos

        # operadores
        if re.search(r'\bdespues de\b|\bdespués de\b|\bposterior a\b|\bluego de\b', txt):
            op = '>'
        elif re.search(r'\bo despues\b|\bo después\b|\bdesde\b|\ba partir de\b', txt):
            op = '>='
        elif re.search(r'\bantes de\b|\banterior a\b', txt):
            op = '<'
        elif re.search(r'\ben\b|\bdel año\b', txt):
            op = '='
        else:
            # si menciona 'nacidos' y un año, por defecto usar '='
            op = None

        m = re.search(r'\b(19|20)\d{2}\b', txt)
        if not m:
            return (None, None), False
        anio = int(m.group(0))
        if op is None:
            op = '='
        return (op, anio), activos

    def generar_consulta_estudiantes_por_anio(self, operador, anio, solo_activos):
        """Genera SQL filtrando por YEAR(fecha_nacimiento) operador año. Incluye estado Activo si se solicita."""
        where_parts = []
        if solo_activos:
            where_parts.append("e.estado = 'Activo'")
        # usar YEAR(fecha_nacimiento) para comparar por año
        operador_sql = operador if operador in ('>','>=','=','<','<=') else '='
        where_parts.append(f"YEAR(e.fecha_nacimiento) {operador_sql} {int(anio)}")
        where_clause = ' AND '.join(where_parts) if where_parts else '1=1'
        return f"""
        SELECT e.nombre, e.apellido, e.fecha_nacimiento
        FROM estudiantes e
        WHERE {where_clause}
        ORDER BY e.id_estudiante ASC
        """

    def handle_user_input(self, user_input):
        try:
            user_input_lower = user_input.lower()
            
            # Primero verificar si es una consulta especial sobre reprobados por materia
            sql_query = None
            
            # Verificar si contiene palabras relacionadas con reprobar
            if re.search(self.special_patterns[0], user_input_lower):
                # Detectar la materia mencionada
                materia = self.detectar_materia_en_consulta(user_input)
                if materia:
                    sql_query = self.generar_consulta_reprobados_materia(materia)
                else:
                    return {
                        'sql_query': None,
                        'results': f"No pude identificar la materia en tu consulta. Materias disponibles: {', '.join(self.materias_disponibles)}",
                        'success': False
                    }
            
            # Verificar si contiene palabras relacionadas con promedio de estudiante
            elif re.search(self.special_patterns[1], user_input_lower):
                # Detectar el estudiante mencionado
                estudiante = self.detectar_estudiante_en_consulta(user_input)
                if estudiante:
                    nombre, apellido = estudiante
                    sql_query = self.generar_consulta_promedio_estudiante(nombre, apellido)
                else:
                    nombres_estudiantes = [f"{nombre} {apellido}" for nombre, apellido in self.estudiantes_disponibles[:5]]
                    return {
                        'sql_query': None,
                        'results': f"No pude identificar el estudiante en tu consulta. Algunos estudiantes disponibles: {', '.join(nombres_estudiantes)}...",
                        'success': False
                    }
            
            # Verificar si contiene palabras relacionadas con materias y conteo de estudiantes
            elif re.search(self.special_patterns[2], user_input_lower):
                # Detectar cantidad y operador (>=, >) según frase
                numero_minimo, operador = self.detectar_cantidad_y_operador(user_input)
                if numero_minimo is not None:
                    sql_query = self.generar_consulta_materias_con_estudiantes(numero_minimo, operador or '>=')
                else:
                    return {
                        'sql_query': None,
                        'results': "No pude identificar la cantidad. Ejemplos: 'materias con más de 3 estudiantes', 'materias con al menos dos alumnos'",
                        'success': False
                    }
            
            # Verificar si contiene palabras relacionadas con profesores sin materias
            elif re.search(self.special_patterns[3], user_input_lower):
                sql_query = self.generar_consulta_profesores_sin_materias()
            
            # Verificar si contiene palabras relacionadas con estudiantes que superan el promedio
            elif re.search(self.special_patterns[4], user_input_lower):
                sql_query = self.generar_consulta_estudiantes_superan_promedio()
            
            # Verificar si contiene palabras relacionadas con top mejores/peores
            elif re.search(self.special_patterns[5], user_input_lower):
                n, orden = self.detectar_top_mejores_peores(user_input)
                sql_query = self.generar_consulta_top_estudiantes(n, orden)
            
            # Filtro por nacimiento (año) y estado activo opcional
            elif re.search(self.special_patterns[6], user_input_lower):
                (op, anio), activos = self.detectar_filtro_nacimiento(user_input)
                if op and anio:
                    sql_query = self.generar_consulta_estudiantes_por_anio(op, anio, activos)
                else:
                    return {
                        'sql_query': None,
                        'results': "No pude identificar el año para el filtro de nacimiento. Ejemplos: 'estudiantes activos nacidos después de 2008', 'alumnos nacidos en 2007 o después'",
                        'success': False
                    }

            # Materias impartidas por un profesor: "materias de <profesor>" o "qué materias da <profesor>"
            elif re.search(self.special_patterns[7], user_input_lower):
                profesor = self.detectar_profesor_en_consulta(user_input)
                if profesor:
                    nombre, apellido = profesor
                    sql_query = self.generar_consulta_materias_de_profesor(nombre, apellido)
                else:
                    algunos = [f"{n} {a}" for n,a in self.profesores_disponibles[:5]]
                    return {
                        'sql_query': None,
                        'results': f"No pude identificar al profesor. Ejemplos: '¿Qué materias da Roberto Castillo?', 'Materias de Elena Vargas'. Profesores: {', '.join(algunos)}...",
                        'success': False
                    }

            # Consulta genérica: "Muéstrame <entidad> de <filtro>"
            elif re.search(self.special_patterns[8], user_input_lower):
                entidad, filtro = self.detectar_consulta_generica(user_input)
                if entidad:
                    sql_query = self.generar_sql_consulta_generica(entidad, filtro)
                else:
                    return {
                        'sql_query': None,
                        'results': "No pude identificar la entidad a mostrar (estudiantes, profesores o materias).",
                        'success': False
                    }
            
            # Contar estudiantes asignados a una materia específica
            # Verificar patrón más flexible para detectar "cuántos estudiantes en/asignados a [materia]"
            elif (re.search(self.special_patterns[12], user_input_lower) or 
                  re.search(r'cu[aá]ntos?\s+estudiantes?\s+.*(en|asignados?\s+a|inscritos?\s+en)', user_input_lower)):
                materia = self.detectar_materia_en_consulta(user_input)
                if materia:
                    sql_query = self.generar_consulta_contar_estudiantes_materia(materia)
                    # Ejecutar consulta para obtener estudiantes
                    results = db_connector.execute_query(sql_query)
                    if results is None:
                        return {
                            'sql_query': sql_query,
                            'results': "Hubo un error al ejecutar la consulta.",
                            'success': False
                        }
                    
                    # Formatear resultados con total y lista de estudiantes
                    if isinstance(results, list):
                        total = len(results)
                        if total > 0:
                            # Agregar fila de total al inicio con formato especial
                            estudiantes_con_total = [{
                                'id_estudiante': '📊 TOTAL',
                                'nombre': f'Total de estudiantes: {total}',
                                'apellido': '',
                                'nombre_materia': materia
                            }]
                            estudiantes_con_total.extend(results)
                            return {
                                'sql_query': sql_query,
                                'results': estudiantes_con_total,
                                'success': True,
                                'count': total
                            }
                        else:
                            return {
                                'sql_query': sql_query,
                                'results': [{
                                    'id_estudiante': '📊 TOTAL',
                                    'nombre': f'Total de estudiantes: 0',
                                    'apellido': '',
                                    'nombre_materia': materia
                                }],
                                'success': True,
                                'count': 0
                            }
                    else:
                        return {
                            'sql_query': sql_query,
                            'results': "No se encontraron resultados para tu consulta.",
                            'success': False
                        }
                else:
                    return {
                        'sql_query': None,
                        'results': f"No pude identificar la materia en tu consulta. Materias disponibles: {', '.join(self.materias_disponibles)}",
                        'success': False
                    }

            # Inserción de estudiante
            elif re.search(self.special_patterns[9], user_input_lower):
                data = self.parsear_insercion_estudiante(user_input)
                if data:
                    ok, msg = self.ejecutar_insert_estudiante(data)
                    return {
                        'sql_query': "INSERT INTO estudiantes (...) VALUES (...)",
                        'results': msg,
                        'success': ok
                    }
                else:
                    return {
                        'sql_query': None,
                        'results': "No pude interpretar los datos del nuevo estudiante. Incluye al menos nombre y formato de fecha YYYY-MM-DD si la indicas.",
                        'success': False
                    }

            # Inserción de profesor
            elif re.search(self.special_patterns[10], user_input_lower):
                data = self.parsear_insercion_profesor(user_input)
                if data:
                    ok, msg = self.ejecutar_insert_profesor(data)
                    return {
                        'sql_query': "INSERT INTO profesores (...) VALUES (...)",
                        'results': msg,
                        'success': ok
                    }
                else:
                    return {
                        'sql_query': None,
                        'results': "No pude interpretar los datos del nuevo profesor. Incluye al menos nombre; fecha YYYY-MM-DD si la indicas.",
                        'success': False
                    }

            # Inserción de materia
            elif re.search(self.special_patterns[11], user_input_lower):
                data = self.parsear_insercion_materia(user_input)
                if data:
                    ok, msg = self.ejecutar_insert_materia(data)
                    return {
                        'sql_query': "INSERT INTO materias (...) VALUES (...)",
                        'results': msg,
                        'success': ok
                    }
                else:
                    return {
                        'sql_query': None,
                        'results': "No pude interpretar los datos de la nueva materia. Asegura 'llamada', 'créditos' (si das), y 'profesor asignado' válido si lo incluyes.",
                        'success': False
                    }
            
            # Si no es una consulta especial, buscar en patrones normales
            if not sql_query:
                # Intentar parsear actualización
                campo, nom, ape, val = self.parsear_instruccion_update(user_input)
                if campo and nom and ape and val is not None:
                    # Si quiere cambiar nombre completo en una sola instrucción: "por NuevoNombre NuevoApellido"
                    if campo == 'nombre' and ' ' in val.strip():
                        partes = val.strip().split()
                        nuevo_nombre = partes[0]
                        nuevo_apellido = ' '.join(partes[1:]) if len(partes) > 1 else ape
                        ok, msg = self.ejecutar_update_nombre_apellido(nom, ape, nuevo_nombre, nuevo_apellido)
                        return {
                            'sql_query': "UPDATE estudiantes SET nombre = %s, apellido = %s WHERE nombre = %s AND apellido = %s",
                            'results': msg,
                            'success': ok
                        }
                    else:
                        ok, msg = self.ejecutar_update_estudiante(campo, nom, ape, val)
                        return {
                            'sql_query': f"UPDATE estudiantes SET {campo} = %s WHERE nombre = %s AND apellido = %s",
                            'results': msg,
                            'success': ok
                        }

                # Intentar actualización de profesor
                pcampo, pnom, pape, pval = self.parsear_instruccion_update_profesor(user_input)
                if pcampo and pnom and pape and pval is not None:
                    if pcampo == 'nombre' and ' ' in pval.strip():
                        partes = pval.strip().split()
                        nuevo_nombre = partes[0]
                        nuevo_apellido = ' '.join(partes[1:]) if len(partes) > 1 else pape
                        ok, msg = self.ejecutar_update_profesor_nombre_apellido(pnom, pape, nuevo_nombre, nuevo_apellido)
                        return {
                            'sql_query': "UPDATE profesores SET nombre = %s, apellido = %s WHERE nombre = %s AND apellido = %s",
                            'results': msg,
                            'success': ok
                        }
                    else:
                        ok, msg = self.ejecutar_update_profesor(pcampo, pnom, pape, pval)
                        return {
                            'sql_query': f"UPDATE profesores SET {pcampo} = %s WHERE nombre = %s AND apellido = %s",
                            'results': msg,
                            'success': ok
                        }

                # Intentar actualización de materia
                mcampo, mnombre, mval = self.parsear_instruccion_update_materia(user_input)
                if mcampo and mnombre and mval is not None:
                    ok, msg = self.ejecutar_update_materia(mcampo, mnombre, mval)
                    return {
                        'sql_query': f"UPDATE materias SET {mcampo} = %s WHERE nombre_materia = %s",
                        'results': msg,
                        'success': ok
                    }

                for pattern, query in self.patterns.items():
                    if re.search(pattern, user_input_lower):
                        sql_query = query
                        break
            
            if not sql_query:
                return {
                    'sql_query': None,
                    'results': "No pude entender tu consulta. Prueba con: 'muéstrame todos los estudiantes', 'cuántos estudiantes hay', 'muéstrame los profesores', 'estudiantes activos', 'muéstrame los estudiantes que reprobaron Matemáticas I', etc.",
                    'success': False
                }
            
            # Ejecutar la consulta
            results = db_connector.execute_query(sql_query)
            if results is None:
                return {
                    'sql_query': sql_query,
                    'results': "Hubo un error al ejecutar la consulta.",
                    'success': False
                }
            
            # Formatear resultados
            if isinstance(results, list) and len(results) > 0:
                return {
                    'sql_query': sql_query,
                    'results': results,
                    'success': True,
                    'count': len(results)
                }
            elif isinstance(results, dict):
                return {
                    'sql_query': sql_query,
                    'results': results,
                    'success': True
                }
            else:
                return {
                    'sql_query': sql_query,
                    'results': "No se encontraron resultados para tu consulta.",
                    'success': False
                }
                
        except Exception as e:
            return {
                'sql_query': None,
                'results': f"Error al procesar tu consulta: {str(e)}",
                'success': False
            }
