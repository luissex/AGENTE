# Agente IA de Bases de Datos

Un agente inteligente que permite consultar una base de datos MySQL usando lenguaje natural a través de una interfaz gráfica.

## 🚀 Características

- **Interfaz gráfica intuitiva** con Tkinter
- **Integración con Groq API** para procesamiento de lenguaje natural
- **Generación automática de consultas SQL** a partir de preguntas en lenguaje natural
- **Base de datos de ejemplo** con datos de un colegio
- **Validación de seguridad** para prevenir consultas peligrosas
- **Manejo robusto de errores**

## 📋 Requisitos Previos

1. **Python 3.7+**
2. **MySQL Server** instalado y funcionando
3. **Cuenta de Groq** con API key

## 🛠️ Instalación

### 1. Clonar o descargar el proyecto

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Configurar variables de entorno
Crear un archivo `.env` en la raíz del proyecto con el siguiente contenido:

```env
# Configuración de Base de Datos
DB_HOST=localhost
DB_USER=tu_usuario_mysql
DB_PASSWORD=tu_contraseña_mysql
DB_DATABASE=colegio_db
DB_PORT=3306

# Configuración de Groq API
GROQ_API_KEY=tu_api_key_groq
GROQ_API_BASE=https://api.groq.com/openai/v1
MODEL_NAME=llama3-70b-8192
```

### 4. Configurar la base de datos
1. Abrir MySQL Workbench o cliente MySQL
2. Ejecutar el script `bd.sql` para crear la base de datos y datos de ejemplo
3. Verificar que la conexión funcione con las credenciales del archivo `.env`

### 5. Obtener API Key de Groq
1. Ir a [https://console.groq.com/](https://console.groq.com/)
2. Crear una cuenta o iniciar sesión
3. Generar una API key
4. Copiar la API key al archivo `.env`

## 🎯 Uso

### Ejecutar la aplicación
```bash
python main.py
```

### Ejemplos de consultas que puedes hacer:
- "¿Cuántos estudiantes hay en total?"
- "Muéstrame todos los profesores activos"
- "¿Cuáles son las materias disponibles?"
- "¿Quién tiene la mejor calificación en matemáticas?"
- "Lista los estudiantes que están reprobados"

## 🔧 Estructura del Proyecto

```
AGENTE/
├── main.py              # Punto de entrada de la aplicación
├── gui.py               # Interfaz gráfica con Tkinter
├── logic_agent.py       # Lógica del agente IA
├── llm_client.py        # Cliente para Groq API
├── db_connector.py      # Conexión a base de datos MySQL
├── config.py            # Configuración y variables de entorno
├── bd.sql               # Script de base de datos de ejemplo
├── requirements.txt     # Dependencias de Python
└── README.md            # Este archivo
```

## 🔒 Seguridad

- Solo se permiten consultas **SELECT** por seguridad
- Se valida que no contengan comandos peligrosos (DROP, DELETE, etc.)
- Manejo de errores para prevenir inyección SQL

## 🐛 Solución de Problemas

### Error de conexión a la base de datos
- Verificar que MySQL esté ejecutándose
- Comprobar las credenciales en el archivo `.env`
- Asegurarse de que la base de datos `colegio_db` existe

### Error de API de Groq
- Verificar que la API key sea válida
- Comprobar que tienes créditos disponibles en Groq
- Verificar la conexión a internet

### Error de dependencias
```bash
pip install --upgrade -r requirements.txt
```

## 📊 Base de Datos

La base de datos incluye:
- **15 estudiantes** con datos completos
- **8 profesores** con especialidades
- **10 materias** de diferentes semestres
- **25 inscripciones** de estudiantes en materias
- **20 calificaciones** de ejemplo

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.
