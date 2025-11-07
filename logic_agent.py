import db_connector
from simple_llm_client import SimpleLLMClient

class Agent:
    def __init__(self):
        self.llm = SimpleLLMClient()
        # Un prompt de sistema para guiar al agente a traducir lenguaje natural a SQL
        self.system_prompt = (
            "Eres un agente que recibe una petición en lenguaje natural y la conviertes en una consulta SQL "
            "válida para una base de datos MySQL. Luego ejecutas la consulta y devuelves los resultados al usuario. "
            "Si la petición no puede satisfacerse, explica por qué."
        )

    def handle_user_input(self, user_input):
        try:
            # Validar entrada del usuario
            if not user_input or len(user_input.strip()) == 0:
                return "Por favor, ingresa una pregunta válida."
            
            # 1. Usar LLM para generar la consulta SQL
            prompt_sql = f"Usuario: {user_input}\nGenera SOLO una consulta SQL SELECT en MySQL. No incluyas explicaciones, solo la consulta SQL."
            sql = self.llm.ask(prompt_sql, system_prompt=self.system_prompt)
            
            # Limpiar y validar la consulta SQL
            sql = sql.strip()
            if not sql.upper().startswith('SELECT'):
                return "Error: Solo se permiten consultas SELECT por seguridad."
            
            # Verificar que no contenga comandos peligrosos
            dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE', 'TRUNCATE']
            if any(keyword in sql.upper() for keyword in dangerous_keywords):
                return "Error: No se permiten consultas que modifiquen la base de datos."
            
            print("Consulta generada:", sql)

            # 2. Ejecutar la consulta
            results = db_connector.execute_query(sql)
            if results is None:
                return "Hubo un error al ejecutar la consulta. Verifica que la pregunta sea clara y específica."

            # 3. Devolver los resultados formateados
            if isinstance(results, list) and len(results) > 0:
                return f"Resultados ({len(results)} registros):\n{results}"
            elif isinstance(results, dict):
                return f"Resultados: {results}"
            else:
                return "No se encontraron resultados para tu consulta."
                
        except Exception as e:
            return f"Error al procesar tu consulta: {str(e)}"
