# 🏗️ Arquitectura del Agente IA de Bases de Datos

Este documento describe la arquitectura y el flujo de funcionamiento del agente IA.

---

## 📐 Diagrama de Arquitectura General

```mermaid
graph TB
    subgraph "Capa de Presentación"
        GUI[GUI - Interfaz Gráfica<br/>gui.py]
    end
    
    subgraph "Capa de Lógica de Negocio"
        AGENT[Agent / DemoAgent<br/>logic_agent.py / demo_agent.py]
        LLM[SimpleLLMClient<br/>simple_llm_client.py]
    end
    
    subgraph "Capa de Acceso a Datos"
        DBCONN[DB Connector<br/>db_connector.py]
    end
    
    subgraph "Capa de Configuración"
        CONFIG[Config<br/>config.py]
        ENV[Archivo .env<br/>Variables de Entorno]
    end
    
    subgraph "Servicios Externos"
        GROQ[Groq API<br/>LLM Service]
        MYSQL[(MySQL Database<br/>colegio_db)]
    end
    
    GUI -->|"1. Usuario ingresa pregunta"| AGENT
    AGENT -->|"2a. Genera SQL con LLM"| LLM
    AGENT -->|"2b. Usa patrones predefinidos"| AGENT
    LLM -->|"3. Solicita generación SQL"| GROQ
    GROQ -->|"4. Retorna SQL generado"| LLM
    LLM -->|"5. SQL generado"| AGENT
    AGENT -->|"6. Ejecuta consulta"| DBCONN
    DBCONN -->|"7. Conecta a BD"| MYSQL
    MYSQL -->|"8. Retorna resultados"| DBCONN
    DBCONN -->|"9. Resultados"| AGENT
    AGENT -->|"10. Respuesta formateada"| GUI
    GUI -->|"11. Muestra resultado"| GUI
    
    CONFIG -->|"Lee configuración"| ENV
    DBCONN -->|"Usa configuración"| CONFIG
    LLM -->|"Usa configuración"| CONFIG
```

---

## 🔄 Flujo de Procesamiento de una Consulta

```mermaid
sequenceDiagram
    participant U as Usuario
    participant G as GUI
    participant A as Agent
    participant L as LLM Client
    participant API as Groq API
    participant DB as DB Connector
    participant MySQL as MySQL DB

    U->>G: Ingresa pregunta en lenguaje natural
    G->>A: handle_user_input(pregunta)
    
    alt Usando LogicAgent (con LLM)
        A->>L: ask(prompt_sql, system_prompt)
        L->>API: POST /chat/completions
        API-->>L: SQL generado
        L-->>A: SQL query
    else Usando DemoAgent (patrones)
        A->>A: Busca patrón en special_patterns
        A->>A: Genera SQL según patrón
    end
    
    A->>A: Valida SQL (solo SELECT)
    A->>A: Verifica comandos peligrosos
    
    A->>DB: execute_query(sql_query)
    DB->>MySQL: Ejecuta consulta SQL
    MySQL-->>DB: Resultados
    DB-->>A: Datos formateados
    
    A->>A: Formatea respuesta
    A-->>G: Respuesta final
    G-->>U: Muestra resultado en interfaz
```

---

## 🧩 Componentes del Sistema

### 1. **Capa de Presentación (GUI)**

**Archivo:** `gui.py`

**Responsabilidades:**
- Interfaz gráfica con Tkinter
- Captura de entrada del usuario
- Visualización de resultados
- Manejo de eventos (botones, Enter)
- Indicadores de procesamiento

**Componentes:**
- `GUI.__init__()`: Inicializa la ventana y componentes
- `GUI.setup_ui()`: Configura la interfaz visual
- `GUI.on_send()`: Maneja el envío de preguntas
- `GUI.process_query()`: Procesa consultas en hilo separado

---

### 2. **Capa de Lógica de Negocio**

#### 2.1. Agent (`logic_agent.py`)

**Responsabilidades:**
- Coordina el flujo de procesamiento
- Integra LLM para generar SQL
- Valida consultas SQL
- Formatea respuestas

**Componentes:**
- `Agent.__init__()`: Inicializa cliente LLM
- `Agent.handle_user_input()`: Procesa entrada del usuario

**Flujo:**
1. Recibe pregunta en lenguaje natural
2. Usa LLM para generar SQL
3. Valida que sea SELECT
4. Ejecuta consulta
5. Formatea y retorna resultados

#### 2.2. DemoAgent (`demo_agent.py`)

**Responsabilidades:**
- Procesamiento con patrones predefinidos
- Soporte para INSERT/UPDATE
- Detección inteligente de entidades
- Generación de SQL específica

**Componentes:**
- `DemoAgent.__init__()`: Carga patrones y listas de entidades
- `DemoAgent.handle_user_input()`: Procesa entrada con patrones
- Métodos de detección: `detectar_materia_en_consulta()`, `detectar_estudiante_en_consulta()`, etc.
- Métodos de generación SQL: `generar_consulta_*()`
- Métodos de inserción/actualización: `ejecutar_insert_*()`, `ejecutar_update_*()`

**Patrones soportados:**
- Consultas básicas (SELECT)
- Consultas especiales (promedios, top N, etc.)
- Inserción de registros (INSERT)
- Actualización de registros (UPDATE)

#### 2.3. SimpleLLMClient (`simple_llm_client.py`)

**Responsabilidades:**
- Comunicación con API de Groq
- Envío de prompts al LLM
- Manejo de respuestas

**Componentes:**
- `SimpleLLMClient.__init__()`: Configura API key y modelo
- `SimpleLLMClient.ask()`: Envía prompt y retorna respuesta

---

### 3. **Capa de Acceso a Datos**

**Archivo:** `db_connector.py`

**Responsabilidades:**
- Gestión de conexiones MySQL
- Ejecución de consultas SQL
- Manejo de errores de conexión
- Formateo de resultados como diccionarios

**Componentes:**
- `get_connection()`: Establece conexión a MySQL
- `execute_query()`: Ejecuta consultas SQL (SELECT, INSERT, UPDATE)

**Características:**
- Usa `mysql.connector` con `dictionary=True` para resultados como diccionarios
- Manejo automático de transacciones (commit para INSERT/UPDATE)
- Cierre automático de conexiones

---

### 4. **Capa de Configuración**

**Archivo:** `config.py`

**Responsabilidades:**
- Carga de variables de entorno
- Configuración de base de datos
- Configuración de API de Groq

**Variables:**
- `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_DATABASE`, `DB_PORT`
- `GROQ_API_KEY`, `GROQ_API_BASE`, `MODEL_NAME`

**Fuente:** Archivo `.env` en la raíz del proyecto

---

## 🔀 Flujos de Ejecución

### Flujo 1: Consulta Simple con LLM (LogicAgent)

```mermaid
flowchart LR
    A[Usuario pregunta] --> B[GUI captura]
    B --> C[Agent.handle_user_input]
    C --> D[LLM genera SQL]
    D --> E[Valida SQL]
    E --> F[DB Connector ejecuta]
    F --> G[MySQL retorna datos]
    G --> H[Agent formatea]
    H --> I[GUI muestra]
```

### Flujo 2: Consulta con Patrones (DemoAgent)

```mermaid
flowchart LR
    A[Usuario pregunta] --> B[GUI captura]
    B --> C[DemoAgent.handle_user_input]
    C --> D{¿Coincide patrón?}
    D -->|Sí| E[Genera SQL específico]
    D -->|No| F[Busca en patrones básicos]
    E --> G[DB Connector ejecuta]
    F --> G
    G --> H[MySQL retorna datos]
    H --> I[DemoAgent formatea]
    I --> J[GUI muestra]
```

### Flujo 3: Inserción/Actualización (DemoAgent)

```mermaid
flowchart LR
    A[Usuario: Agrega/Modifica] --> B[GUI captura]
    B --> C[DemoAgent.handle_user_input]
    C --> D[Detecta comando INSERT/UPDATE]
    D --> E[Parsea datos del comando]
    E --> F[Valida datos]
    F --> G[Genera SQL INSERT/UPDATE]
    G --> H[DB Connector ejecuta]
    H --> I[MySQL confirma]
    I --> J[DemoAgent retorna mensaje]
    J --> K[GUI muestra confirmación]
```

---

## 🛡️ Validaciones y Seguridad

### Validaciones en LogicAgent

```mermaid
flowchart TD
    A[SQL generado por LLM] --> B{¿Empieza con SELECT?}
    B -->|No| C[Error: Solo SELECT permitido]
    B -->|Sí| D{¿Contiene comandos peligrosos?}
    D -->|Sí| E[Error: Comandos no permitidos]
    D -->|No| F[SQL válido]
    F --> G[Ejecutar consulta]
```

**Comandos peligrosos bloqueados:**
- DROP
- DELETE
- UPDATE (en LogicAgent)
- INSERT (en LogicAgent)
- ALTER
- CREATE
- TRUNCATE

### Validaciones en DemoAgent

- Validación de campos permitidos para UPDATE
- Verificación de existencia de registros antes de UPDATE
- Validación de formato de fechas (YYYY-MM-DD)
- Validación de emails únicos
- Verificación de existencia de profesores para asignación de materias

---

## 📊 Estructura de Archivos y Dependencias

```mermaid
graph TD
    MAIN[main.py] --> GUI[gui.py]
    GUI --> AGENT1[logic_agent.py]
    GUI --> AGENT2[demo_agent.py]
    AGENT1 --> LLM[simple_llm_client.py]
    AGENT1 --> DBCONN[db_connector.py]
    AGENT2 --> DBCONN
    LLM --> CONFIG[config.py]
    DBCONN --> CONFIG
    CONFIG --> ENV[.env]
    
    AGENT2 --> DBCONN2[db_connector.py]
    DBCONN --> MYSQL[(MySQL)]
    DBCONN2 --> MYSQL
    LLM --> GROQ[Groq API]
```

---

## 🔧 Tecnologías Utilizadas

### Frontend
- **Tkinter**: Interfaz gráfica de usuario
- **Threading**: Procesamiento asíncrono de consultas

### Backend
- **Python 3.7+**: Lenguaje principal
- **mysql-connector-python**: Conexión a MySQL
- **requests**: Cliente HTTP para API de Groq
- **python-dotenv**: Gestión de variables de entorno

### Servicios Externos
- **Groq API**: Servicio de LLM para generación de SQL
- **MySQL**: Base de datos relacional

---

## 📝 Notas de Implementación

### Manejo de Hilos
- Las consultas se ejecutan en hilos separados para no bloquear la GUI
- Uso de `threading.Thread` con `daemon=True`

### Formato de Resultados
- Los resultados de la BD se retornan como listas de diccionarios
- Cada diccionario representa una fila con nombres de columnas como claves

### Manejo de Errores
- Try-catch en todos los niveles
- Mensajes de error descriptivos para el usuario
- Logging de errores en consola para debugging

### Extensibilidad
- Fácil agregar nuevos patrones en `DemoAgent`
- Posibilidad de cambiar el modelo LLM en configuración
- Arquitectura modular permite intercambiar componentes

---

*Última actualización: Basado en el código actual del proyecto*

